"""Follow the two upper layouts in the open KiCad sensor panel. Ctrl+C stops."""
import sys
import time
from pathlib import Path

deps = Path(__file__).resolve().parents[1] / ".pcb-work" / "deps"
if deps.exists():
    sys.path.insert(0, str(deps))
from kipy import KiCad
from kipy.board_types import Via, ArcTrack, Vector2

PAIRS = [
    ("Front right", "Left", "C9=C3,C42=C32,U21=U13,C40=C30,R60=R38,U20=U12,D3=D1,Q16=Q14,C38=C28,C39=C29,Q7=Q5,R70=R48,C10=C6,R69=R47,C41=C31,R65=R43,R67=R45,U19=U11,R15=R13,R62=R40,R66=R44,R9=R1,J16=J14,R68=R46,R61=R39,R64=R42,R63=R41,U22=U14"),
    ("Front left", "Right", "C7=C11,C37=C47,U17=U25,C35=C45,R49=R71,U16=U24,D2=D4,Q15=Q17,C33=C43,C34=C44,Q6=Q8,R59=R81,C8=C12,R58=R80,C36=C46,R54=R76,R56=R78,U15=U23,R14=R16,R51=R73,R55=R77,R6=R12,J15=J17,R57=R79,R50=R72,R53=R75,R52=R74,U18=U26"),
]
STEP = 23_700_000

def snapshot(board):
    if board.name != "Sensor-Breakouts.kicad_pcb":
        raise RuntimeError("Open Sensor-Breakouts.kicad_pcb only.")
    parts = {p.reference_field.text.value:p for p in board.get_footprints()}
    if len(parts.keys() - {"FID1","FID2","FID3","H1","H2","H3","H4"}) != 112:
        raise RuntimeError("Panel parts changed. Check the reference mapping.")
    copper = list(board.get_tracks()) + list(board.get_vias())
    nets = {n.name:n for n in board.get_nets()}
    state = []
    changes = ([], [], [])
    for src, dst, refs in PAIRS:
        for row, sheet in enumerate((src, dst)):
            prefix = "/" + sheet + "/"
            shift = Vector2.from_xy(0, STEP * (1-row))
            placements = {}
            wires = {}
            for pair in refs.split(","):
                a, b = pair.split("=")
                f = parts[(a,b)[row]]
                pos = f.position + shift
                placements[a] = (pos.x,pos.y,round(f.orientation.degrees % 360,5),int(f.layer))
                if row and placements[a] != master[a]:
                    if f.locked or placements[a][3] != master[a][3]:
                        raise RuntimeError("Locked or flipped part " + b)
                    f.position = Vector2.from_xy(*master[a][:2])
                    f.orientation = parts[a].orientation
                    changes[0].append(f)
            for item in copper:
                if not item.net.name.startswith(prefix):
                    continue
                obj = item.clone()
                obj.net = nets["/"+dst+"/"+item.net.name[len(prefix):]]
                fields = ("position",) if isinstance(obj,Via) else (("start","mid","end") if isinstance(obj,ArcTrack) else ("start","end"))
                for field in fields:
                    setattr(obj,field,getattr(obj,field)+shift)
                key = (type(obj).__name__,obj.proto.SerializeToString(deterministic=True))
                wires.setdefault(key,[]).append(item if row else obj)
            if not row:
                master, wanted = placements, wires
            else:
                for k in wanted.keys() | wires.keys():
                    existing, desired = wires.get(k,[]), wanted.get(k,[])
                    changes[1].extend(existing[len(desired):])
                    changes[2].extend(desired[len(existing):])
            state.append((tuple(placements.values()),tuple(sorted((k,len(v)) for k,v in wires.items()))))
    if any(i.locked for i in changes[1]):
        raise RuntimeError("A bottom route is locked.")
    return state, changes

def apply(board, changes):
    moved, removed, added = changes
    token = board.begin_commit()
    try:
        if removed:
            board.remove_items(removed)
        if moved:
            board.update_items(moved)
        if added:
            board.create_items(added)
        board.push_commit(token,"Sync upper sensor layouts to lower copies")
    except BaseException:
        board.drop_commit(token)
        raise

def main():
    client = KiCad()
    board = client.get_board()
    last = None
    pending = None
    print("Watching upper J16 and J15. Stop with Ctrl+C before undoing or editing lower copies.")
    while True:
        state, changes = snapshot(board)
        if last is not None and last[1::2] != state[1::2]:
            raise RuntimeError("Lower row changed independently. Stopped to preserve it.")
        if any(changes):
            if pending == state:
                if last is None and input("The rows differ. Copy the top layouts down? [y/N] ").lower() != "y":
                    return
                fresh, edits = snapshot(board)
                if fresh != state:
                    pending = None
                    continue
                apply(board, edits)
                print("Synced. Save in KiCad when ready.")
                last, check = snapshot(board)
                if any(check):
                    raise RuntimeError("Review the latest sync in KiCad before continuing.")
                pending = None
            else:
                pending = state
        else:
            last = state
            pending = None
        time.sleep(1.2)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Stopped.")

