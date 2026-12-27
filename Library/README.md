# STM32F411 Mobile Robot KiCad 10 libraries

The project uses global library nicknames. This directory contains copies for distribution. Keep the installed files outside the checkout.

1. Open **Preferences → Configure Paths** and locate `KICAD10_3RD_PARTY`.
2. Copy the required `.kicad_sym` files, `.pretty` folders and `.3dshapes` folders into that directory. Keep each folder name intact.
3. In **Manage Symbol Libraries** and **Manage Footprint Libraries**, add the installed copies to the **Global Libraries** tabs. Use the filename without its extension as the nickname. Update existing entries if necessary.

| References | Symbol | Footprint library | STEP model |
| --- | --- | --- | --- |
| SW1–SW3 | Switch:SW_Push | XUNPU | XUNPU.3dshapes/TS-1088-AR02016.step |
| U3 | MotorDrivers | MotorDrivers | MotorDrivers.3dshapes/DRV8411PWP.step |
| R33 | Device resistor | BMS | BMS.3dshapes/HoLR1206_5mR.step |
| D1–D4, Q5–Q8 | Existing schematic symbols | IR_Optics | IR_Optics.3dshapes |

The IR_Optics variants trim the body silkscreen on the side facing the development board. Their pads, fabrication outlines and courtyards retain the original geometry. The Custom_devboards STM32 footprint has its silkscreen and courtyard inset by 1.5 mm at each short end and 1 mm at each side.

The colored models approximate the [XUNPU switch](https://www.lcsc.com/product-detail/C720477.html), [TI PowerPAD package](https://www.ti.com/lit/ds/symlink/drv8411.pdf) and [HoLR1206 shunt](../Datasheets/BMS_Component_Datasheets/HoLR1206.pdf). Use manufacturer drawings for mechanical tolerances.

The XUNPU, MotorDrivers and IR_Optics footprints derive from KiCad Button_Switch_SMD, Package_SO and LED_THT libraries. Copies of KiCad STEP models accompany custom footprints where referenced. Credit to the KiCad library contributors under [CC BY-SA 4.0 with the KiCad library exception](https://www.kicad.org/libraries/license/).
