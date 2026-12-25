# V1.3.2 sensor breakouts

The [host](../Micromouse.kicad_pcb) and sensor tabs use a 2.54 mm pitch. Use one permanent right-angle header per module. The lower sheet names identify panel copies. Follow the host port table for assembly.

## Edit two layouts

Use the [source board](Sensor-Breakouts.kicad_pcb) with the [shared optical schematic](Optical.kicad_sch). The [source render](Sensor-Breakouts.png) shows a four-board set. Use the [fabrication panel](Fabrication/Sensor-Panel.kicad_pcb) for batch production.

| Edit this board | Lower copy | Host ports | Fabrication columns |
| --- | --- | --- | --- |
| Top left J16, front right | J14, left | J12 and J13 | Odd rows 1 and 3, even rows 2 |
| Top right J15, front left | J17, right | J11 and J10 | Odd rows 2, even rows 1 and 3 |

### Sync and export in one step

1. Edit the upper pair in KiCad 10. Save the source board and close the source and fabrication PCB editors.
2. Double-click [Sync-and-Export.cmd](Sync-and-Export.cmd). The command replaces lower-row placements, routing, vias and net-assigned copper zones from the matching upper boards. Lower-only edits to these items will be overwritten.
3. After the success message, use [Gerber.zip](Fabrication/Gerber.zip) for the 12-board panel. The command also refreshes the [drawing](Fabrication/Sensor-Panel.pdf), [combined outline and score layer](Fabrication/Sensor-Panel-Edge_Cuts.gm1) and [render](Fabrication/Sensor-Panel.png).

Keep the tab anchors, outlines, sheet names and 23.7 mm row spacing fixed. Apply footprint definition and schematic changes across the shared project separately. The command uses KiCad 10?s bundled Python and CLI. It refills zones, checks schematic parity and runs DRC on both boards before publishing. The console prints the folder containing reports and backups under `.pcb-work`.

## Layout and fit

Each body measures 24.9 x 14.5 mm. Mount type B on J10 and J11 and type A on J12 and J13. Side IR pairs face rearward. Verify fit with unpopulated samples. Keep the emitter above the receiver. The ToF sensor is 6.6 mm farther inboard and rotates 180 degrees between layouts. Check the zone orientation in firmware.

The 20.8 x 4.2 mm extension carries seven 1.8 mm pads with 1 mm plated holes on 2.54 mm centers. Pad 1 is square. The host has matching holes and no sensor slots.

Separate the bare modules before installing headers. Fit a 1x7 right-angle male header on the optical face with its long legs pointing up. Align square pad 1 (5 V) with square pad 1 on the host. Seat the insulator against the underside, square the module, then solder both boards. Trim exposed leads as needed. The KiCad model puts the lower edge about 20.7 mm below the host underside. Check chassis clearance, header dimensions and pin alignment on a sample before batch assembly.

## Fabrication

Order from the [12-board panel](Fabrication/Sensor-Panel.kicad_pcb). The editable four-board layout is below the V-cut minimum size. The production panel measures 84.7 x 99.8 mm and provides six matched pairs, enough for three robots. Use 1.6 mm FR-4.

- Double-side V-score full height at 5, 29.9, 54.8 and 79.7 mm from the left. Score full width at 5, 23.7, 28.7, 47.4, 52.4, 71.1, 76.1 and 94.8 mm from the top. The 5 mm intermediate strips are scrap. Separate the bare modules before fitting the optics.
- Mill the tab recesses through the score into the adjacent strip. Each shoulder includes a 0.4 mm diameter circular relief in Edge.Cuts. Ask CAM to predrill these nonplated reliefs before routing if needed. Confirm this small relief diameter and the scores across the tab tips before ordering. Use the combined [outline and score plot](Fabrication/Sensor-Panel-Edge_Cuts.gm1) with matching copper, mask, silk and drill files.
- The removable side rails are 5 mm wide. The sensor ground pours stop 0.45 mm from the center score on the editable pair. The top and bottom rails are 5 mm wide. The side rails carry four 2 mm nonplated tooling holes and three top-side fiducials in an L. Fiducials have 1 mm copper, 2 mm mask openings.

See JLCPCB's [V-cut guide](https://jlcpcb.com/blog/v-cut-panelization-standards) and [fiducial guidance](https://jlcpcb.com/blog/pcb-fiducials).

## Parts

[Sensor-BOM.csv](Sensor-BOM.csv) covers one set. Multiply by three to populate the panel.

Register [ToF_Headers](../Library/ToF_Headers.pretty) in the KiCad global footprint table. Keep the [assembly models](../Library/ToF_Headers.3dshapes) under the host project Library folder. The module uses the KiCad 10 horizontal pin header model. Verify the selected part against this model before ordering.
