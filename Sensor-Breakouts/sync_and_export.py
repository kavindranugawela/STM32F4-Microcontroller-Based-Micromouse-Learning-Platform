"""Sync saved sensor masters and publish a checked KiCad 10 fabrication set."""
from pathlib import Path
from collections import Counter
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

import pcbnew as pcb

ROOT = Path(__file__).resolve().parent
SOURCE = Path("Sensor-Breakouts.kicad_pcb")
PANEL = Path("Fabrication/Sensor-Panel.kicad_pcb")
CLI = Path(sys.executable).with_name("kicad-cli.exe")
PAIRS = {"Front right": "Left", "Front left": "Right"}
OFFSET = pcb.VECTOR2I(0, 23700000)


def check_closed():
    for board in (SOURCE, PANEL):
        if (ROOT / board.with_name("~" + board.name + ".lck")).exists():
            raise RuntimeError(f"Save and close {board.name} in KiCad, then rerun.")


def items(board):
    return list(board.GetTracks()) + list(board.Zones())


def sync(path):
    board = pcb.LoadBoard(str(path))
    footprints = {(f.GetSheetname(), f.GetPath().AsString().split("/")[-1]): f
                  for f in board.GetFootprints() if f.GetSheetname()}
    for upper, lower in PAIRS.items():
        for (sheet, symbol), master in footprints.items():
            if sheet != upper:
                continue
            copy = footprints[lower, symbol]
            if master.GetLayer() != copy.GetLayer():
                raise ValueError(f"Layer mismatch at {copy.GetReference()}")
            copy.SetOrientation(master.GetOrientation())
            copy.SetPosition(master.GetPosition() + OFFSET)
            if copy.GetReference().startswith("J"):
                # The panel generator uses fixed slot locations.
                expected = 111900000 if upper == "Front right" else 138100000
                if master.GetPosition() != pcb.VECTOR2I(expected, 69500000):
                    raise ValueError("Tab anchor moved. Check the panel outline.")
        for obj in items(board):
            if obj.GetNetname().startswith(f"/{lower}/"):
                board.Delete(obj)
        counts = Counter()
        for obj in items(board):
            if not obj.GetNetname().startswith(f"/{upper}/"):
                continue
            target = board.FindNet(obj.GetNetname().replace(f"/{upper}/", f"/{lower}/", 1))
            if not target:
                raise ValueError(f"Missing matching net for {obj.GetNetname()}")
            clone = obj.Duplicate(False) if isinstance(obj, pcb.ZONE) else obj.Duplicate()
            if isinstance(obj, pcb.ZONE):
                clone = pcb.Cast_to_ZONE(clone)
                clone.UnFill()
                counts["zones"] += 1
            else:
                counts["tracks and vias"] += 1
            clone.Move(OFFSET)
            board.Add(clone)
            clone.SetNet(target)
        print(upper, "->", lower, dict(counts), flush=True)
    pcb.SaveBoard(str(path), board)


def publish(stage, outputs, backup):
    previous = [f for f in outputs if (ROOT / f).exists()]
    for f in previous:
        (backup / f).parent.mkdir(exist_ok=True, parents=True)
        shutil.copy2(ROOT / f, backup / f)
    installed = []
    try:
        for f in outputs:
            os.replace(stage / f, ROOT / f)
            installed.append(f)
    except BaseException:
        for f in reversed(installed):
            if f in previous:
                shutil.copy2(backup / f, ROOT / f)
            else:
                (ROOT / f).unlink()
        raise


def build():
    check_closed()
    work = ROOT.parent / ".pcb-work"
    work.mkdir(exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix="sensor-", dir=work))
    print("Reports and backups:", stage, flush=True)
    inputs = [SOURCE, SOURCE.with_suffix(".kicad_pro"), Path("build_panel.py")]
    inputs.extend(f.relative_to(ROOT) for f in ROOT.glob("*.kicad_sch"))
    inputs.extend(f.relative_to(ROOT) for f in ROOT.glob("*.kicad_dru"))
    originals = {f: (ROOT / f).read_bytes() for f in inputs}
    for f, data in originals.items():
        (stage / f).write_bytes(data)

    def run(*args):
        subprocess.run(args, cwd=stage, check=True)

    def check(board, *flags):
        run(CLI, "pcb", "drc", "--refill-zones", "--save-board",
            "--exit-code-violations", *flags, "-o", board.stem + ".rpt", board)

    sync(stage / SOURCE)
    check(SOURCE, "--schematic-parity")
    run(sys.executable, "build_panel.py")
    check(PANEL)

    outline = PANEL.with_name("Sensor-Panel-Edge_Cuts.gm1")
    plot = ("-l", "Edge.Cuts", "--common-layers", "User.1")
    run(CLI, "pcb", "export", "pdf", *plot, "--black-and-white",
        "-o", PANEL.with_suffix(".pdf"), PANEL)
    run(CLI, "pcb", "export", "gerbers", *plot, "-o", "Fabrication/", PANEL)
    for board, size in [(SOURCE, "1500"), (PANEL, "1800")]:
        run(CLI, "pcb", "render", "--side", "top", "--width", size, "--height",
            size, "-o", board.with_suffix(".png"), board)

    run(CLI, "pcb", "export", "gerbers", "-l",
        "F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,F.Paste",
        "-o", "export/", PANEL)
    run(CLI, "pcb", "export", "drill", "--excellon-separate-th", "-o", "export/", PANEL)
    archive = PANEL.with_name("Gerber.zip")
    files = [stage / outline] + sorted(f for f in (stage / "export").iterdir()
                                      if f.suffix != ".gbrjob")
    expected = Counter(".gm1 .gtl .gbl .gts .gbs .gto .gbo .gtp .drl .drl".split())
    if Counter(f.suffix for f in files) != expected:
        raise ValueError("Incomplete fabrication set")
    with zipfile.ZipFile(stage / archive, "w", zipfile.ZIP_DEFLATED) as bundle:
        for f in files:
            end = b"M30" if f.suffix == ".drl" else b"M02*"
            if not f.read_bytes().rstrip().endswith(end):
                raise ValueError(f"Incomplete export {f.name}")
            bundle.write(f, f.name)
    with zipfile.ZipFile(stage / archive) as bundle:
        if bundle.testzip():
            raise ValueError("ZIP integrity check failed")
    check_closed()
    if any((ROOT / f).read_bytes() != data for f, data in originals.items()):
        raise RuntimeError("Inputs changed during the build. Rerun using the latest save.")
    outputs = [SOURCE, SOURCE.with_suffix(".png"), PANEL, PANEL.with_suffix(".png"),
               PANEL.with_suffix(".kicad_pro"), PANEL.with_suffix(".pdf"), outline, archive]
    publish(stage, outputs, stage / "backup")
    print("Updated", ROOT / archive, flush=True)


if __name__ == "__main__":
    build()

