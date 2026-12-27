# STM32F411 Mobile Robot

The **STM32F411 Mobile Robot** is a mini mobile robot for learning embedded systems, electronics and autonomous navigation. The KiCad design combines a Black Pill development board, dual DC motor control, wheel encoder inputs and four optical sensor boards on a 70 × 100 mm motherboard.

[Explore the hardware](#v133) | [View the schematics](docs/hardware/V1.3-schematics.pdf) | [Set up STM32CubeIDE](docs/STM32CubeIDE-Setup-Guide-v5.0.pdf)

## What you can learn

- **PCB design and assembly.** Follow the KiCad workflow from schematic design and component selection through PCB layout, fabrication and hand soldering. The design favors affordable, easy-to-source parts and includes more challenging SMD packages for practice. Supplier links in the schematics help with sourcing.
- **STM32 programming and motor control.** Use STM32CubeIDE to configure timers, generate PWM for the DRV8411 motor driver and read wheel encoders. The UART port supports serial debugging and telemetry with an optional Bluetooth serial module.
- **Sensor fusion and navigation.** Combine wheel encoder readings with the LSM6DSV IMU and LIS2MDL magnetometer to estimate heading and motion. Compare infrared and time-of-flight (ToF) measurements for wall following, obstacle detection and path planning.
- **Mapping.** Explore simultaneous localization and mapping (SLAM) using the 8 × 8 distance measurements from the VL53L8CX sensors. ST lists SLAM among the [VL53L8CX applications](https://www.st.com/resource/en/datasheet/vl53l8cx.pdf). SLAM remains a firmware experiment to develop and test.
- **Battery management.** Trace how the 2S LiPo protection circuit monitors both cells and how passive balancing works in the released design.

This platform is designed for education and experimentation. It is not intended for competitive robotics.

## Releases

| Version | Main changes | Status |
|---|---|---|
| [V1.3.3](https://github.com/kavindranugawela/STM32F411-Mobile-Robot/releases/tag/v1.3.3) | Compact 1.50 mm slots, narrower sensor tabs and restored housing outlines | Latest release |
| [V1.3.2](https://github.com/kavindranugawela/STM32F411-Mobile-Robot/releases/tag/v1.3.2) | Permanent 2.54 mm right-angle sensor headers | Previous release |
| [V1.3.1](https://github.com/kavindranugawela/STM32F411-Mobile-Robot/releases/tag/v1.3.1) | Matched 2.54 mm tabs to four angled slots and rerouted the motherboard | Previous release |
| [V1.3.0](https://github.com/kavindranugawela/STM32F411-Mobile-Robot/releases/tag/v1.3.0) | Introduced VL53L8CX and IR breakouts with a separate fabrication panel | Previous release |
| [V1.2](https://github.com/kavindranugawela/STM32F411-Mobile-Robot/releases/tag/v1.2) | Added BMS and magnetometer, updated motor driver, component placement and routing | Previous release |
| [V1.1](https://github.com/kavindranugawela/STM32F411-Mobile-Robot/releases/tag/v1.1) | Single-sided SMT components, improved placement and routing | Previous release |
| [V1.0](https://github.com/kavindranugawela/STM32F411-Mobile-Robot/releases/tag/v1.0) | Initial repository and original PCB | First release |

[All releases](https://github.com/kavindranugawela/STM32F411-Mobile-Robot/releases) · [V1.1 source](https://github.com/kavindranugawela/STM32F411-Mobile-Robot/tree/v1.1) · [V1.0 source](https://github.com/kavindranugawela/STM32F411-Mobile-Robot/tree/v1.0)

## V1.3.3

Four sensor boards combine VL53L8CX time-of-flight sensing with IR emitters and phototransistors. Each board solders into an angled slot on the motherboard.

The seven contacts now use **1.50 mm pitch**. The shorter slots leave more room for ground copper. The battery compartment and display housing outlines are back on the front silkscreen.

| Top view | Angled view |
|---|---|
| ![V1.3.3 sensor slots and housing outlines](Assembly/V1.3.3-top.png) | ![V1.3.3 with four fitted sensor boards](Assembly/V1.3.3-angle.png) |

| Sensor-facing isometric view | Front sensor view |
|---|---|
| ![Isometric view showing the sensor faces](Assembly/V1.3.3-sensor-isometric.png) | ![Front view showing the sensor modules](Assembly/V1.3.3-sensor-front.png) |

**Hardware testing is pending.** KiCad reported zero ERC and DRC errors on the motherboard and editable breakouts. The motherboard has 50 warnings. Check the [validation notes](docs/hardware/V1.3.3-notes.md) before fabrication.

[Motherboard](Micromouse.kicad_pro) · [Schematics](docs/hardware/V1.3-schematics.pdf) · [Sensor boards and panel](Sensor-Breakouts/README.md) · [Assembly guide](docs/hardware/V1.3-breakouts.md)

### Setup and libraries

- [STM32CubeIDE Setup Guide v5.0](docs/STM32CubeIDE-Setup-Guide-v5.0.pdf) and [editable Word document](STM32CubeIDE%20Setup%20Guide.docx).
- [Custom KiCad library setup and model notes](Library/README.md).
