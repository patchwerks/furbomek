# Hardware reference sources

The October 28, 2026 [manifest](manifest.json) records the original URLs, classifications, sizes and hashes. The Freenove files below are also in the repository’s pinned vendor archive. Component and patent links open the original publications. To check a complete local archive, place each download at its manifest path and run `shasum -a 256 -c MANIFEST.sha256` in that directory.

## Identified hardware

| Reference | Match and limits |
|---|---|
| [FNM0019B V3.1 schematic](freenove/FNM0019B-V3.1-controller.pdf) | Applicable to observed V3.1 controller silkscreen; not measured continuity/rail acceptance |
| [V3 calibration graph](freenove/CalibrationGraph-for-V3.pdf) | Explicit 90 mm scale bar and chassis alignment outline; source for sheet 07 |
| [V3 tutorial](freenove/Tutorial-for-V3.pdf) | V3-family plate illustrations, assembly and control references |
| [V3 battery guide](freenove/AboutBattery-for-V3.pdf) | Stock chassis batteries, not the modified head's four-AA supply |
| [Troubleshooting](freenove/TroubleShooting.pdf) | Vendor family guide, not a diagnosis of the actual unit |
| [ATmega2560 family datasheet](https://ww1.microchip.com/downloads/en/devicedoc/atmel-2549-8-bit-avr-microcontroller-atmega640-1280-1281-2560-2561_datasheet.pdf) | Includes the bootloader-identified robot MCU; not board connector wiring |
| [ESP8266EX datasheet](https://www.espressif.com/sites/default/files/documentation/0a-esp8266ex_datasheet_en.pdf) | Observed Wi-Fi chipset; module wiring/firmware remain separate |

Freenove documents were copied from the existing [complete pinned archive](../../docs/hardware/vendor/freenove/INDEX.md), commit `1596c5ffe07a262fa7dc6d0189de6c2321270278`, with its [original license](freenove/LICENSE.txt). V2/V3.0/V3.2 drawings remain there for comparison, not as installed V3.1 pin maps. All publisher notices remain intact.

The handheld has separately bootloader-identified ATmega328P; its [manufacturer document portal](https://www.microchip.com/en-us/product/ATMEGA328P?tab=documents) is relevant. No exact handheld PCB schematic, legacy RF silicon marking or servo part number was verified here. Do not label an unrelated board schematic or servo datasheet as an exact match.

## Furby patent family: comparison, not exact-unit identification

- [US6149490](https://patentimages.storage.googleapis.com/3b/a5/02/056427284106a1/US6149490.pdf): original motor/cam/linkage and control figures; [source](https://patents.google.com/patent/US6149490A/en).
- [US6497607](https://patentimages.storage.googleapis.com/06/78/60/223c7b97fc94f6/US6497607.pdf): related reversible-drive/coordinated-motion embodiment; [source](https://patents.google.com/patent/US6497607B1/en).
- [US6544098](https://patentimages.storage.googleapis.com/82/75/e2/13a4a9268abff4/US6544098.pdf): related speech/electronics/motor material; [source](https://patents.google.com/patent/US6544098B1/en).

The owner's two-wire/coupled-motion description matches the mechanism class. No model marking establishes the exact head generation, original PCB, sensor, speaker or motor part number. These are **patent-described comparison references**, not an as-built modified-head schematic. Do not add 2005/2012/Connect manuals under exact-match labels without evidence. Basic two-wire motor control does not require resolving the original generation.

## Proposed drivers: not installed

- [TI DRV8833 datasheet](https://www.ti.com/lit/ds/symlink/drv8833.pdf).
- [Adafruit #3297 guide](https://cdn-learn.adafruit.com/downloads/pdf/adafruit-drv8833-dc-stepper-motor-driver-breakout-board.pdf).
- Amazon alternative: [Adafruit #2448 guide](https://cdn-learn.adafruit.com/downloads/pdf/adafruit-tb6612-h-bridge-dc-stepper-motor-driver-breakout.pdf), [TB6612FNG chip datasheet](https://www.adafruit.com/datasheets/TB6612FNG_datasheet_en_20121101.pdf), and [manufacturer pinouts](https://learn.adafruit.com/adafruit-tb6612-h-bridge-dc-stepper-motor-driver-breakout/pinouts). Its STBY pull-up differs from default-low DRV8833 SLP. Do not copy reset wiring between carriers blindly.

No archived reference grants runtime authority, proves installed acceptance, or establishes facade fit/payload.
