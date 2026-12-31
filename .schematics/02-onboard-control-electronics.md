---
created: 2026-09-22T00:00:17Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Sheet 02 — Controller net map

[Open the vector drawing](02-onboard-control-electronics.svg) · [PNG export](02-onboard-control-electronics.png) · [Original FNM0019B V3.1 schematic](reference/freenove/FNM0019B-V3.1-controller.pdf)

## How to read the drawing

The [POWER-area marking](../docs/hardware/evidence/2026-10-16/power-button-v3.1-closeup.jpg)
identifies V3.1. [Bootloader records](../docs/hardware/hardware.json) identify
the robot ATmega2560 and the host bridge ATmega328P. The [V4.1 marking](../docs/hardware/evidence/2026-10-15/remote-board-v4.1-marking.jpg)
belongs to the handheld. The guarded command radio uses P1. P2 hosts the
[marked ESP-01 / ESP8266EX](../docs/hardware/evidence/2026-10-15/robot-radio-closeup.jpg).
Radio module silicon at P1 is unconfirmed.

The two 2 × 4 sketches show **contact count only**. Tables use the manufacturer's
schematic pin identifiers. Looking at the solder side, antenna end or mating
face can reverse an apparent ordering. Confirm pin 1, ground and orientation
with all supplies isolated before using a contact. “Open” means the V3.1
drawing shows no continuing board net. Module-side circuitry still matters.

## P1 and P2

| Pin | P1 · NRF24L01 reference | Mega net | P2 · ESP-01 reference | Mega net or rail |
|---:|---|---|---|---|
| 1 | GND | GND | UTXD | PH0 / D17 / RXD2 |
| 2 | 3V3 | 3.3 V | GND | GND |
| 3 | CE | PH6 / D9 | CH_PD | 3.3 V |
| 4 | CSN | PB0 / D53 / SS | GPIO2 | Open |
| 5 | SCK | PB1 / D52 | GPIO16 per PDF | Open |
| 6 | MOSI | PB2 / D51 | GPIO0 | Open |
| 7 | MISO | PB3 / D50 | VCC | 3.3 V |
| 8 | IRQ | PD2 / D19 / RXD1 | URXD | PH1 / D16 / TXD2 |

On P2 the module transmit line reaches the Mega receive input and vice versa.
The symbol's pin 5 name is transcribed literally. It does not identify an
accessible module GPIO or prove level tolerance. Verify the actual revision
and levels. Do not assume a 3.3 V input tolerates a 5 V output. The robot
radio's CE/CSN declarations are [9 and 53](../firmware/freenove-guard/avr/guard_runtime.cpp).
The [handheld reference](../firmware/freenove-guard/patches/FNHRRemote.h.patch)
uses 9 and 10 on a different MCU. See the [RF hold](../docs/hardware/controller-baseline.md#radio-hold).

## P3 · schematic symbol view

The left column runs 1 → 8 down the PDF. The right runs 16 → 9 down.
The orientation on the installed board remains unverified.

| Left | Net | Right | Net |
|---:|---|---:|---|
| 1 | GND | 16 | 3.3 V |
| 2 | GND | 15 | 3.3 V |
| 3 | GND | 14 | 5 V |
| 4 | GND | 13 | 5 V |
| 5 | PF1 / A1 | 12 | PE5 / D3 / OC3C |
| 6 | PF0 / A0 | 11 | PE4 / D2 / OC3B |
| 7 | PD0 / D21 / SCL | 10 | PJ1 / D14 / TXD3 |
| 8 | PD1 / D20 / SDA | 9 | PJ0 / D15 / RXD3 |

R20 and R21 pull the I²C nets to 5 V in the drawing. P3 rail labels do not
establish current capacity. D2 and D3 are PWM candidates only. Confirm timer
ownership against the actual build and protect a separate disable and fault
path before assigning head pins. See [timer analysis](../docs/hardware/controller-baseline.md#head-admission-and-timer-limits).

## Servo banks

| Logical leg | Joint A / B / C | Connector numbers | Supply enable |
|---:|---|---|---|
| 1 | D22 / D23 / D24 | Servo 1 / 2 / 3 | U3 · PK7 / A15 |
| 2 | D25 / D26 / D27 | Servo 4 / 5 / 6 | U3 · PK7 / A15 |
| 3 | D28 / D29 / D30 | Servo 7 / 8 / 9 | U3 · PK7 / A15 |
| 4 | D39 / D38 / D37 | Servo 18 / 17 / 16 | U4 · PK6 / A14 |
| 5 | D36 / D35 / D34 | Servo 15 / 14 / 13 | U4 · PK6 / A14 |
| 6 | D33 / D32 / D31 | Servo 12 / 11 / 10 | U4 · PK6 / A14 |

The PDF symbols mark signal, positive and return. Read the local silk for
each bank. Both TD1583 enable inputs use pin 7, active high, with R4 and R7
10 kΩ pull-downs. The two outputs feed nine connectors each through L1 or L2.
U1 and U2 are AO4407 devices in the input path with S1. They do not perform
the MCU's two-bank disable. The generic library still names A13. The
[Guard patch](../firmware/freenove-guard/patches/FNHRBasic.patch) removes
automatic switching and the Guard runtime controls PK7 and PK6. Leave A13
out of the V3.1 bank map.

The [pinned FNHR archive](../docs/hardware/vendor/freenove/firmware/FNHR.zip)
provides logical assignments in `FNHR/src/FNHRBasic.cpp:466–490`. It gives
no physical leg registration or servo limit for this build. In particular,
use [leg 4](movements/poke.md) until orientation is verified.

## Power telemetry

The drawing routes VDC through R14/R15 to PF7/A7 with C11. The stock source
uses A6 and A8 in its reference calculation. Its two arrays of 25 samples
produce an average of rolling peaks. Short dips may be missed. This is chassis
telemetry only. It cannot measure AA voltage, motor current or cutoff time.
See `FNHRBasic.h:73–87` and `FNHRBasic.cpp:85–107,423–426` in the archive.
P4 is the body USB path through U7. Do not confuse body maintenance USB with
the [host's handheld cable](04-control-path-blueprint.md).

[Programming reference](https://docs.freenove.com/projects/fnk0031/en/latest/fnk0031/codes/tutorial/Programming.html) · [Revision and license index](../docs/hardware/vendor/freenove/INDEX.md)

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Mapped the two eight-contact modules, P3 and all eighteen logical servo signals to V3.1.
