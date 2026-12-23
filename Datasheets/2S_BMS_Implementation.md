# V1.2 2S BMS implementation

The V1.2 power sheet implements cell protection and passive balancing for two matched 1S LiPo cells in series. Each cell has a maximum charge voltage of 4.20 V. The continuous pack-current design target is 2 A with suitable JST PH contacts and 24 AWG leads.

## Cell and charger connections

| Connector | Pin 1 | Pin 2 |
|---|---|---|
| J8, lower cell | B−, lower-cell negative | BM, lower-cell positive |
| J9, upper cell | BM, upper-cell negative | B+, upper-cell positive |
| J6, protected charging port | GND, protected negative | +VBAT, pack positive |

Viewed from above with the PH header keys at the top, the cell headers have negative on the left and positive on the right. Battery cables are sold in both polarities, so verify each lead before connection. BM joins the two cells in series. Keep B− and BM separate from the protected system ground.

Charging requires an external 8.4 V CC/CV charger with current and termination appropriate to the cells. V1.2 has no fitted fuse, temperature cutoff or state-of-charge gauge.

## Protection and balancing parts

| Function | References | Parts |
|---|---|---|
| 2S cell protection | U7 | HY2120-CB |
| Charge/discharge switches | Q10, Q11 | AO4406A, SOIC-8 |
| Current shunt | R33 | HoLR1206, 5 mΩ, 1 W |
| Cell balancing control | U8, U9 | HY2213-BB3A |
| Bleed switches | Q12, Q13 | AO3400A |
| Bleed resistors | R35, R37 | 43 Ω, 1 W, 2512 |
| Battery headers | J8, J9 | JST B2B-PH-K-S(LF)(SN), 2 mm pitch |

Exact supplier links, footprints and recorded component ratings are in the [implemented BOM](2S_BMS_Implemented_BOM.csv).

## Values and calculations

| Parts | Purpose and nominal calculation | Design source |
|---|---|---|
| R30/C20 and R31/C21 | 330 Ω / 100 nF protection-IC supply and midpoint filters. RC = 33 µs and fc = 4.82 kHz. | HY2120 V15, printed p10 |
| R32 | 2 kΩ limits current into the protection IC's CS pin. | HY2120 V15, printed p10 |
| R34/C22 and R36/C23 | 100 Ω / 100 nF balancing-controller supply filters. RC = 10 µs. | HY2213 V05, printed p8 |
| R35/R37 | While enabled, I = Vcell / 43 Ω. At 4.20 V, I = 97.7 mA and P = V²/R = 0.410 W per resistor. | Implemented 43 Ω value and Ohm's law |
| R33 | Shunt dissipation at the 2 A design target is I²R = 0.020 W. | Implemented 5 mΩ value |
| Q10/Q11 and R33 | The on-sheet overcurrent estimate is 0.200 V / (2 × 12.5 mΩ + 5 mΩ) ≈ 6.7 A at 4.5 V gate drive and 25 °C. Gate voltage, MOSFET temperature and resistance change the trip point. | Schematic design estimate |

The protection schematic records nominal cell thresholds of 4.28 V overvoltage and 2.90 V undervoltage. Filter RC values describe the input filters. The protection IC's internal timing sets fault delays.

C20–C23 are 100 nF, 50 V, X7R, ±10% Samsung parts. Check their effective capacitance with bias, temperature and aging. The upper balance channel returns to BM and the lower channel to B−. The nominal bleed currents apply while each channel is enabled.

[HY2120 datasheet](https://www.lcsc.com/datasheet/C116509.pdf) · [HY2213 datasheet](https://www.lcsc.com/datasheet/C113632.pdf) · [AO4406A datasheet](https://www.aosmd.com/sites/default/files/res/datasheets/AO4406A.pdf)

## Libraries and checks

Custom BMS symbols, the shunt footprint and STEP model are copied into the repository's Library directory. Their installed copies use global KiCad libraries outside the checkout. Follow the [library setup guide](../Library/README.md) on another computer.

The [HoLR1206 manufacturer drawing](BMS_Component_Datasheets/HoLR1206.pdf) accompanies the custom shunt footprint.

The complete V1.2 schematic uses A4 sheets and revision V1.2. See the [release validation record](../docs/hardware/V1.2-validation.md) for digital checks and remaining warnings. Load, thermal and fault testing remain to be completed.
