# STM32F4 Micromouse Learning Platform

A compact hardware platform for learning micromouse sensing, motor control, and embedded-system integration. The **70 × 100 mm PCB** brings together an STM32F411 Black Pill development board, four infrared sensor pairs, two motor drivers, an inertial sensor, and display and communication connectors.

**By Kavindra Nugawela** · Approved hardware: **V1.1** · Current hardware branch: `main`

| Hardware version | Design | Status |
|---|---|---|
| [V1.0](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/tree/v1.0) | Original PCB, with components on both faces | Archived version |
| [V1.1](https://github.com/kavindranugawela/STM32F4-Microcontroller-Based-Micromouse-Learning-Platform/tree/v1.1) | Single-sided SMT components | Approved; current `main` |
| V1.2 | BMS addition | In development locally; not released |

## PCB

KiCad renders of the current board, with the controller and peripheral connections above the 2S LiPo battery compartment. SMT components are placed on one face; through-hole components may occupy either face. Component models are shown where available.

| Front | Back |
|---|---|
| ![Front PCB render](docs/images/pcb/pcb-top-3d.png) | ![Back PCB render](docs/images/pcb/pcb-bottom-3d.png) |

<details>
<summary>Copper routing and silkscreen</summary>

| Front layers | Back layers |
|---|---|
| ![Front copper and silkscreen](docs/images/pcb/pcb-front.svg) | ![Back copper and silkscreen](docs/images/pcb/pcb-back.svg) |

</details>

## Hardware

### Power and battery connections

The battery-system connector exposes battery, ground, and charging connections. A slide switch controls the motor supply, while an **AMS1117-5.0** provides the 5 V rail. Capacitors, supply test points, and a power LED support setup and troubleshooting.

![Power regulation and distribution schematic](docs/images/schematics/power.svg)

### STM32 controller

An **STM32F411CEU6 Black Pill** development board connects the sensor inputs, emitter controls, motor-drive signals, encoder inputs, I2C buses, UART, buttons, and LEDs.

![STM32F411 controller schematic](docs/images/schematics/controller.svg)

### Infrared wall sensing

Four **TSAL6100** IR emitters use **AO3400A** MOSFET drivers. Four **PT334-6B** phototransistors provide receiver signals for the front-left, front-right, left, and right sensing positions.

![Four IR emitter and receiver circuits](docs/images/schematics/ir-sensors.svg)

### Motors and encoders

Two **DRV8871** drivers independently control the drive motors. Each channel includes supply decoupling and a current-limit resistor; six-pin motor connectors also carry encoder signals, 3.3 V, and ground.

![Motor-driver and encoder-connector schematic](docs/images/schematics/motor-drivers.svg)

### Inertial sensing

The onboard **LSM6DSOX** accelerometer and gyroscope connect through the second I2C bus, with local decoupling and configuration resistors.

![LSM6DSOX IMU schematic](docs/images/schematics/imu.svg)

### Display and external interfaces

The first I2C bus serves the **0.96-inch OLED connector** and **MPU-9250 module header**. A separate UART connector includes BSS138 level-shifting circuitry and a BAT760 supply diode.

![OLED, auxiliary IMU and UART interface schematic](docs/images/schematics/interfaces.svg)

### Buttons and indicators

Three push buttons provide user inputs. Blue and red status LEDs, together with the separate green power indicator, provide visible board feedback.

![Push-button and status-LED schematic](docs/images/schematics/controls.svg)

## Design files and documents

- [Complete schematics — PDF](docs/hardware/Micromouse-Schematics.pdf)
- [STM32CubeIDE Setup Guide v5.0 — PDF](docs/STM32CubeIDE-Setup-Guide-v5.0.pdf) · [Editable Word document](STM32CubeIDE%20Setup%20Guide.docx)
- [KiCad project](Micromouse.kicad_pro) · [PCB layout](Micromouse.kicad_pcb)

Datasheets, BOMs, manufacturing exports, custom libraries, and backups are kept locally and excluded from version control.
