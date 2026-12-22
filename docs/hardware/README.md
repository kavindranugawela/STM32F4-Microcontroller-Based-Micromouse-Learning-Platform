# Main-branch hardware documentation

The schematic PDF, schematic illustrations and PCB views in this directory's parent tree were exported from **main**, source commit `d123768c635742f1d54144c1a0ad99403224a711`, on 22 December 2026 with KiCad CLI 10.0. They depict the original layout with components on both PCB faces.

The documentation update preserves all `.kicad_pcb`, `.kicad_sch` and `.kicad_pro` files byte for byte. Images from `V1.1-Single-side-components` were not reused. Section illustrations are crops of the newly exported main-branch schematic sheets.

The shared STM32CubeIDE Setup Guide v5.0 is included as PDF and editable Word, matching the single-sided branch. It covers firmware setup and peripheral configuration rather than a branch-specific PCB layout.

## Regenerating exports

Run from a checkout of the branch whose hardware you intend to document. Do not overwrite these images with exports from another branch.

```powershell
kicad-cli sch export svg -o docs/images/schematics/ Micromouse.kicad_sch
kicad-cli sch export pdf -o docs/hardware/Micromouse-Schematics.pdf Micromouse.kicad_sch
kicad-cli pcb export svg --mode-single --page-size-mode 2 --exclude-drawing-sheet -l F.Cu,F.Silkscreen,Edge.Cuts -o docs/images/pcb/pcb-front.svg Micromouse.kicad_pcb
kicad-cli pcb export svg --mode-single --page-size-mode 2 --exclude-drawing-sheet --mirror -l B.Cu,B.Silkscreen,Edge.Cuts -o docs/images/pcb/pcb-back.svg Micromouse.kicad_pcb
kicad-cli pcb render --side top --width 1400 --height 1600 --quality high --background opaque -o docs/images/pcb/pcb-top-3d.png Micromouse.kicad_pcb
kicad-cli pcb render --side bottom --width 1400 --height 1600 --quality high --background opaque -o docs/images/pcb/pcb-bottom-3d.png Micromouse.kicad_pcb
```

3D models depend on the library paths stored in the existing board. Configure those paths on another computer if needed; missing models do not remove their footprints from the PCB.

The seven section SVGs use the original sheet coordinates below as their `viewBox`; all coordinates are in schematic page units. Retain the complete exported sheets beside them.

| Exported sheet | Section | View box (x y width height) |
|---|---|---|
| Micromouse.svg | power.svg | 15 20 117 58 |
| Micromouse.svg | controller.svg | 16 81 117 97 |
| Micromouse.svg | controls.svg | 135 20 138 52 |
| Micromouse-IR Emitter Reciever.svg | ir-sensors.svg | 11 25 271 133 |
| Micromouse-Motor Drivers.svg | motor-drivers.svg | 57 29 181 127 |
| Micromouse-Communication and Devices.svg | imu.svg | 145 40 105 81 |
| Micromouse-Communication and Devices.svg | interfaces.svg | 41 40 102 128 |
