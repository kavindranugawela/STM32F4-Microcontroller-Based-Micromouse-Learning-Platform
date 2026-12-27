# STM32F4 Micromouse Learning Platform

## Built for learning electronics and PCB design

This project is an educational platform for learning electronics, embedded systems and the complete PCB workflow, from schematic design and component selection to PCB layout, assembly and testing. These learning goals apply across all versions.

Component selection aims to keep parts affordable and easy to source, with supplier links provided for purchasing. Components and footprints favor beginner-friendly hand soldering. More challenging SMD packages are also included so learners can develop their soldering skills through practice. The hardware brings together sensors, motor control and power circuits, with battery protection included in the BMS-equipped versions.

The STM32F411 provides a way to learn STM32CubeIDE workflows, peripheral configuration, timers and PWM, firmware development and debugging. Learners can combine encoder, IMU, magnetometer, infrared and ToF measurements to explore sensor fusion, wall following, path planning and other navigation algorithms.

Additional interfaces include a UART port for an external Bluetooth serial module, serial telemetry or debugging, giving learners another way to communicate with and inspect the robot.

The VL53L8CX multizone ToF sensors also provide distance data for experiments in mapping, obstacle detection and simultaneous localization and mapping (SLAM). ST lists SLAM among the sensor's [robotics applications](https://www.st.com/resource/en/datasheet/vl53l8cx.pdf). These are learning and firmware development opportunities. This project has not yet demonstrated or validated SLAM.

**This platform is intended for learning and experimentation. It is not intended for competitive micromouse use.**

## Releases

| Version | Main changes | Status |
|---|---|---|
| [V1.3.3](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.3.3) | Compact 1.50 mm slots, narrower sensor tabs and restored housing outlines | Latest release |
| [V1.3.2](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.3.2) | Permanent 2.54 mm right-angle sensor headers | Previous release |
| [V1.3.1](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.3.1) | Matched 2.54 mm tabs to four angled slots and rerouted the motherboard | Previous release |
| [V1.3.0](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.3.0) | Introduced VL53L8CX and IR breakouts with a separate fabrication panel | Previous release |
| [V1.2](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.2) | Added BMS and magnetometer, updated motor driver, component placement and routing | Previous release |
| [V1.1](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.1) | Single-sided SMT components, improved placement and routing | Previous release |
| [V1.0](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases/tag/v1.0) | Initial repository and original PCB | First release |

[All releases](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/releases) · [V1.1 source](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/tree/v1.1) · [V1.0 source](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/tree/v1.0)

## V1.3.3

This STM32F411 micromouse is a learning platform for PCB design, soldering and sensor fusion. Four sensor boards combine VL53L8CX time-of-flight sensing with IR emitters and phototransistors. Each board solders into an angled slot on the motherboard.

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
