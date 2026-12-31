---
created: 2026-09-22T00:00:17Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Sheet 03 — Legacy head circuit

[Open the vector drawing](03-head-actuation-control-deck.svg) · [PNG export](03-head-actuation-control-deck.png) · [Proposed replacement](08-head-direct-drive.md)

## What the photographs establish

The owner traced the two active conductors between the modified head and
the output of a separate yellow deck. The black holder inside the deck
supplies four AA cells. The owner observed that the blue dial varies the
speed of the eyes, ears and beak together. No additional control cable to
the robot or movement handheld is established.

| Drawing feature | Source and confidence | Still unknown |
|---|---|---|
| Black holder and board | Traced views 3–5 show a pair from the holder and a second pair exiting the enclosure. The owner identifies the cells. | Chemistry, arrangement, loaded voltage and polarity |
| Lid controls | Traced views 4–6 and the lid photograph show two colored controls and a three-terminal potentiometer. Each input group is represented by one line. | Contact truth table, electrical levels and potentiometer taper |
| Relay board | Close-ups show two Songle SRD-05VDC-SL-C relays, heat sink, four screw terminals and control connectors. | Actual terminal order and switching waveform. The relay coil marking does not rate the motor. |
| Paired clips and pins | Traced views 1–2 show the two ends. This is an observed two-conductor interface. | Neither color establishes a permanent ground, polarity or safe test voltage. |
| Coupled movement | One reversible motor and cam train is a plausible explanation. | Internal termination, remaining circuitry, reversal, PWM, sensor and safe duty cycle |

A loose multipin plug in an earlier photograph does not establish a second
active input. The [patent family](reference/README.md) illustrates a possible
mechanism. Its processor, motor, optical encoder and original generation remain
unconfirmed on this modified head. The [audio path](05-furby-audio-mechanism.md)
uses a separate owner-reported speaker.

## Evidence needed before replacement

1. With all energy sources isolated, trace where the pair terminates. Identify
   the cell configuration, wire condition and any surviving control electronics.
2. Characterize the separate working deck under controlled conditions with
   suitable instruments. Record loaded supply, differential output across
   the pair, direction, waveform, startup demand and duration, running current
   across the cam, stopping and temperature. Avoid a forced stall. Do not
   connect either lead to a GPIO, servo header or assumed ground.
3. If direct drive is supported, qualify [sheet 08](08-head-direct-drive.md)
   independently. Use only one driver on the pair. No tether or manual
   action belongs in normal operation. Timed pulses cannot verify position.

## Legacy fallback only

[Issue 10](https://github.com/patchwerks/furbomek/issues/10) concerns the old
interface. A USB data interface has never been established on this deck.
Do not transfer the handheld's USB or MCU identity to it. If the original
board must be retained, characterize its contacts, voltages, reference,
reversal, speed control and fault behavior before selecting a protected
electrical interface. Any retained board belongs inside the robot.

Both alternatives require inactive boot and reset, bounded motion, release
on timeout or link loss, interlocked direction changes, jam protection and an
independent cutoff. Log actual test conditions and measured limits. No such
head acceptance is recorded. See [hardware observations](../docs/hardware/hardware.json)
and [the physical gate](../docs/hardware/head-integration-plan.md#3-measure-the-head-and-mounting-envelope).

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Replaced speculative control wiring with the traced power and output groups.
