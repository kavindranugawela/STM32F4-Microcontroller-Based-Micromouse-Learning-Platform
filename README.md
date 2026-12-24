# STM32F4 Micromouse Learning Platform

## Releases

| Version | Main changes | Status |
|---|---|---|
| [V1.2.1](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.2.1) | Symmetric staggered GND stitching vias and learning-focused documentation | Latest release |
| [V1.2](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.2) | Added BMS and magnetometer, updated motor driver, component placement and routing | Previous release |
| [V1.1](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.1) | Single-sided SMT components, improved placement and routing | Previous release |
| [V1.0](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.0) | Initial repository and original PCB | First release |

[All releases](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases) · [V1.1 source](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/tree/v1.1) · [V1.0 source](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/tree/v1.0)

## V1.2.1

The **70 × 100 mm** STM32F411 platform is for learning PCB design, electronics, sensors and sensor fusion. Component and footprint choices prioritize approachable SMT soldering, easy assembly and straightforward implementation. It is not intended for competitive micromouse use.

**By Kavindra Nugawela** · Current hardware on `main` · KiCad 10

### 3D board views

SMT components occupy the front face. The IR emitters and receivers are fitted on the back. The lower board area provides the 2S LiPo battery compartment. Renders show available component models, including the custom switch, motor-driver and shunt models.

| Front | Back |
|---|---|
| ![V1.2.1 front 3D PCB render](docs/images/pcb/pcb-top-3d.png) | ![V1.2.1 back 3D PCB render](docs/images/pcb/pcb-bottom-3d.png) |

![V1.2.1 angled 3D PCB render](docs/images/pcb/pcb-isometric-3d.png)

### Ground-plane stitching

**25 additional GND stitching vias** join the top and bottom ground planes with solid connections. Each via uses a **0.7 mm diameter and 0.3 mm drill**.

The pattern starts at the bottom and uses staggered rows with **10 mm horizontal pitch**, **5 mm alternate-row offset** and **8.66 mm row spacing**. Positions are mirrored about the centerline. Where either side lacks clearance or ground copper on both faces, both corresponding positions are skipped.

### Power and battery management

Two **JST PH 2 mm** headers connect two separate 1S LiPo cells in series. J8 connects the lower cell between **B− and BM**, and J9 connects the upper cell between **BM and B+**. Each cell has a 4.20 V maximum charge voltage. The continuous design target is **2 A total pack current**, shared by the motors and other loads.

The **HY2120-CB** protection IC controls two **AO4406A** N-channel MOSFETs. The protection circuit monitors cell overvoltage, cell undervoltage and discharge overcurrent. A **5 mΩ, 1 W HoLR1206 shunt** forms part of the current-sensing path. The schematic estimates an overcurrent trip near **6.7 A** under its stated gate-drive and resistance assumptions. This estimate is separate from the 2 A continuous design target.

Each cell has a **HY2213-BB3A** balancing controller, an **AO3400A** MOSFET and a **43 Ω, 1 W** bleed resistor. The nominal balancing current while enabled is **97.7 mA at 4.20 V**, with approximately **0.41 W** dissipated in each bleed resistor.

Charging uses an **external 8.4 V CC/CV charger** connected through the protected J6 charging port. An **AMS1117-5.0** supplies the 5 V rail, and the slide switch controls the motor supply. Supply capacitors, test points and the green power indicator support setup and troubleshooting. Battery-lead polarity must match the header pinout.

[BMS implementation and calculations](Datasheets/2S_BMS_Implementation.md) · [BMS parts and LCSC links](Datasheets/2S_BMS_Implemented_BOM.csv)

### STM32 controller

An **STM32F411CEU6 Black Pill** development board connects the IR inputs and emitter controls, motor-driver inputs, encoder signals, I2C buses, UART, buttons and status LEDs. The PCB retains the development board's header-pad arrangement and uses a smaller silkscreen outline and courtyard.

### IMU and magnetometer

The **LSM6DSV** accelerometer and gyroscope connect to the controller through I2C bus 2. Its footprint is centered on the micromouse's longitudinal axis. An adjacent **LIS2MDL** magnetometer connects to the IMU's auxiliary I2C interface for sensor-hub operation.

The IMU address pin is strapped low. The host I2C pull-ups remain fitted. Firmware must configure the sensor hub and enable the auxiliary bus's internal pull-ups. Local **0603 capacitors** provide decoupling, and extended LGA pads support hand soldering.

### Infrared wall sensing

Four **TSAL6100** infrared emitters and four **PT334-6B** phototransistor receivers provide front-left, front-right, left and right sensing. **AO3400A** MOSFETs switch the emitters, with gate resistors and pull-downs.

The left/right pairs are mirrored about the board centerline. Their placement moves inward to match the resized development-board outline. Matching silkscreen trims on all eight optical footprints keep the body markings clear of the development-board pads.

### Motors and encoders

One **DRV8411PWP** dual H-bridge controls both motors through two input pins per channel. Each bridge uses a **0.20 Ω, 1 W** sense resistor, giving a nominal **1 A winding-current regulation threshold** from the driver's 0.20 V reference.

The motor connectors carry the two motor outputs, encoder signals, 3.3 V and ground. Motor-output tracks use a consistent **0.4 mm width**. Placement and routing retain the existing connector locations and wide motor-supply path.

### Display and communication interfaces

I2C bus 1 serves the **0.96-inch OLED connector** and the **MPU-9250 / auxiliary I2C header**. The auxiliary header retains its position beneath the development board.

A separate UART connector includes **BSS138** level-shifting circuitry and a **BAT760** supply diode. RX and TX retain straight routing through their original board corridor.

### Buttons and indicators

Three **XUNPU TS-1088-AR02016** tactile switches provide user inputs in a **3.9 × 3 × 2 mm** package. Red and blue status LEDs provide firmware-controlled feedback, alongside the green power indicator.

### Custom KiCad libraries

Custom symbols, footprints and STEP models are archived in `Library`. Install these copies in KiCad's user library directory and register them globally using their existing nicknames. The library setup guide includes the directory structure and installation steps.

[Library setup and model notes](Library/README.md)

### Design files and documents

- [Complete schematics — PDF](docs/hardware/Micromouse-Schematics.pdf)
- [STM32CubeIDE Setup Guide v5.0 — PDF](docs/STM32CubeIDE-Setup-Guide-v5.0.pdf) · [Editable Word document](STM32CubeIDE%20Setup%20Guide.docx)
- [KiCad project](Micromouse.kicad_pro) · [PCB layout](Micromouse.kicad_pcb)
- [Front copper and silkscreen](docs/images/pcb/pcb-front.svg) · [Back copper and silkscreen](docs/images/pcb/pcb-back.svg)
- [V1.2.1 design checks and remaining warnings](docs/hardware/V1.2.1-validation.md)

V1.2.1 passes ERC and has zero DRC errors, zero unconnected items and zero schematic-to-PCB mismatches. **54 placement and silkscreen warnings remain**, including the IR/header courtyard interactions and the R24/SW2 courtyard overlap. Board fabrication and hardware testing are pending.
