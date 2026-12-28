# ESP-Truck-Dash-Enclosure

<p align="center"><img src="assets/social_preview.png" alt="ESP-Truck-Dash-Enclosure banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/ESP-Truck-Dash-Enclosure/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/ESP-Truck-Dash-Enclosure/actions/workflows/ci.yml)
[![Format: STEP](https://img.shields.io/badge/CAD-AP214%20STEP-0ea5e9)](step/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Two-piece ESP32 truck-dashboard module enclosure CAD (`STEP`)** shipped with both **15 mm** and **20 mm** top-lid depth variants to accommodate low-profile displays or deeper wiring harnesses/connectors inside automotive cabs.

## Files & Clearance Variants
| File | Role | Notes |
|---|---|---|
| `step/Bottom Part.STEP` | Base housing | Common base shared by both lid variants |
| `step/Dash Module Top Part 15mm.STEP` | Shallow top lid | `15 mm` internal/lid height variant for compact PCBs |
| `step/Dash Module Top Part 20mm.STEP` | Deep top lid | `20 mm` variant for taller connectors/harnesses |

## Viewing, Editing & Printing
1. Open any `.STEP` file in **FreeCAD**, **Fusion 360**, **SolidWorks**, or **Onshape** (or slice directly in **PrusaSlicer / Bambu Studio / OrcaSlicer**, which import `.STEP` natively).
2. For cabin heat resistance in truck dashboards, print in **ASA**, **ABS**, or **PETG** rather than PLA.
3. Verify PCB hole alignment and harness strain-relief clearances with your specific ESP module before batch fabrication.

## Running Automated Hygiene Checks
```bash
python -m unittest discover -s tests -v
```

## Author & License
Authored by **Muhammad Zeeshan** ([GitHub](https://github.com/m-zeeshanbaitussalam)) · [MIT License](LICENSE)
