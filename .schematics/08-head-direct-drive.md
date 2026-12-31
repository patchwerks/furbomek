---
created: 2026-12-12T12:06:18Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Sheet 08 — Direct onboard head drive

[Open the drawing](08-head-direct-drive.svg) · [Controller baseline](../docs/hardware/controller-baseline.md) · [Integration stages](../docs/hardware/head-integration-plan.md)

**Proposed.** The [preferred design](../PLAN.md#24-head-drive) reuses the
robot Mega, radio pair and four-AA holder if the two active leads terminate
at a compatible motor. The head has no qualified
driver, pin assignment, Hermes action or telemetry. This sheet grants no
permission to wire, power, transmit, flash, move or purchase anything.
The [radio hold](../docs/hardware/controller-baseline.md#radio-hold) includes
boot and telemetry that could transmit.

## What the two leads establish

**Observed and owner-reported.** Four AAs feed the separate
[yellow deck](03-head-actuation-control-deck.md). One active pair reaches the
head. The eyes, ears and beak move together and the knob changes speed.
The [hardware record](../docs/hardware/hardware.json) documents two relays
and a potentiometer. A relay coil marking cannot establish motor voltage.

**Inferred.** A reversible brushed DC motor could explain the motion.
The pair could also feed electronics. [Stage 3](https://github.com/patchwerks/furbomek/issues/63)
requires an unpowered trace first. If direct drive is unsuitable, stop here
and reassess the [legacy board](https://github.com/patchwerks/furbomek/issues/10).
Never parallel its outputs with a new bridge. Legacy USB discovery, button
emulation and exact Furby generation are unnecessary for the direct path.

**TBD.** The original system must be characterized in isolation from the
chassis. Record cell chemistry and arrangement, loaded pack voltage, and
the differential waveform and polarity across the pair. Neither lead is an
assumed ground. Capture startup peak current and duration, running current
at the hardest point in the cycle, stopping, duty and heat. A steady meter
reading can miss peaks. Avoid forced stalls. The
[mounting envelope](07-chassis-reference-measurements.md) leaves the
insulated cradle, cell access, cable sweep, antenna clearance, mass and
balance unverified. The removable cathedral cover is optional.

## Command and reply paths

**Recorded chassis route.** On November 23, 2026, Hermes on Brodex reached
the Mac service over a private SSH-forwarded socket. USB ended at the
ATmega328P handheld. Its radio exchanged frames with the V3.1 robot's radio
and ATmega2560. Robot replies returned through the handheld and Mac. The
robot had no USB tether. The ESP-01 is a separate diagnostic interface.
The [mixed Mega and retained three-cycle handheld](../docs/hardware/firmware.json)
differ from this checkout. The eight supported chassis actions belong to
October. Neither record establishes head control or current power state.

**Proposed head-only route.** [Stage 5](https://github.com/patchwerks/furbomek/issues/65)
extends that transport. No second MCU or radio is assumed. No external
yellow cable, knob, button or joystick controls a gesture.

1. Check versions and capabilities at the host, handheld and Mega before
   enabling outputs. The [bridge](../firmware/freenove-guard/avr/remote_main.cpp)
   validates and re-encodes frames. Use distinct head messages and bounded
   presets. Earlier builds already use IDs 8–10 for gestures and 11–187 for
   bench functions. Deny unknown combinations, alternate arming paths,
   concurrent gait and raw GPIO, PWM, serial or reset requests.
2. Bypass chassis ARM in **both** host preflight and action execution.
   The November Mac `verify_bench_arm()` check and ordinary action path can
   each start the Mega's staged A15/PK7 then A14/PK6 enables before action
   validation. Both leg banks must stay inactive from startup through
   rejection, completion and shutdown. Verify the rails independently.
3. The Mega must enforce mode, rate, sequence, local expiry (TTL) and
   interlocks. Match each reply to its request. Report acceptance separately
   from completion and DISARM. Distinguish unsupported requests, interruption,
   expiry and faults. Lost or stale replies must never restart or extend
   motion. Ordering alone provides no sender authentication. A completion
   report cannot establish movement, absolute pose or speech synchronization.

## Proposed power and shutdown boundaries

| Path | Evidence required before acceptance |
|---|---|
| Head supply | Keep AA positive separate from chassis positive. Require a source fuse sized to the wiring, independent DC actuator disconnect, protected motor input and local bypass. Check connector ratings, strain relief, reverse polarity, voltage sag and braking transients. A fuse cannot detect every jam. |
| Return and control | Return motor current directly from the bridge to AA negative. Keep it out of GPIO, signal jumpers, USB and the handheld. The non-isolated proposal requires a verified common logic reference, compatible levels and no backfeed. Both local output leads can change polarity. |
| Direction and stop | Enforce mutually exclusive drive in hardware and firmware. Qualify the stopped state, delay before reversal and independent jam timeout. Local STOP has unconditional priority. Completion, DISARM, STOP, fault, expiry or loss of host, interface, heartbeat or RF must disable the bridge, disconnect hardware PWM, force inactive outputs and discard pending motion. |
| Reset and power loss | Require default-off hardware through bootloader, reset, brownout and stalled execution. Verify all removal and restoration orders of USB, chassis cells and head AAs, including AAs live with an unpowered Mega. Require fresh admission after recovery. Never restart automatically. Isolate all sources before handling. |

Normal DISARM releases the drive without a reset. Emergency STOP and faults
remain latched until deliberate recovery. The chassis POWER switch alone
cannot be assumed to cut the independent AA branch.

**No always-live AA divider.** The [chassis ADC](../docs/hardware/vendor/freenove/firmware/FNHR.zip)
uses A7 and averages rolling peaks (`FNHRBasic.h` and `Power::Sampling()`).
It cannot establish AA voltage, motor current or physical cutoff. A
quarter-scale divider from a hypothetical 6 V pack would present 1.5 V
open-circuit. With Mega VCC at zero, the ADC pin's absolute upper limit is
0.5 V. This risks backfeeding the MCU. Leave sensing disconnected pending
a switched or isolated design, verified external reference, range and power sequencing.
See [Microchip ATmega2560 family, p. 355](https://ww1.microchip.com/downloads/en/devicedoc/atmel-2549-8-bit-avr-microcontroller-atmega640-1280-1281-2560-2561_datasheet.pdf#page=355).

## Carrier references only

| Candidate | Published limits and design consequences |
|---|---|
| [Adafruit #3297](https://learn.adafruit.com/adafruit-drv8833-dc-stepper-motor-driver-breakout-board/pinouts) · [TI DRV8833, pp. 3–14](https://www.ti.com/lit/ds/symlink/drv8833.pdf#page=3) | 2.7–10.8 V. The **VMotor** terminal has polarity protection. The **VM** pin bypasses it. The stock 0.2 Ω shunt and 160–240 mV trip range imply **0.8–1.2 A** chopping thresholds before shunt tolerance. Check startup at the low end and safe load at the high end. Chopping establishes neither a continuous rating nor jam detection. |
| #3297 shutdown | SLP defaults low and disables the bridges. When enabled, inputs 00 coast and 11 brake. FLT is active-low and open-drain. Require suitable logic bias and a local shutdown latch that prevents the chip's automatic overcurrent retry or thermal recovery from restarting motion. |
| [Adafruit #2448](https://learn.adafruit.com/adafruit-tb6612-h-bridge-dc-stepper-motor-driver-breakout/pinouts) · [Toshiba TB6612FNG, pp. 2–5](https://www.adafruit.com/datasheets/TB6612FNG_datasheet_en_20121101.pdf#page=2) | Carrier motor input 4.5–13.5 V, separate logic VCC 2.7–5.5 V. Toshiba lists 1 A at VM ≥ 4.5 V and 0.4 A at 2.5 V ≤ VM < 4.5 V without PWM. The lower chip range does not qualify this carrier. The 3.2 A figure is a single 10 ms absolute maximum. Four hypothetical 1.2 V cells in series leave just 0.3 V nominal margin above 4.5 V before sag. |
| #2448 shutdown | STBY low disables both outputs, but the carrier pulls STBY high through 10 kΩ. Require independently verified default-off bias. With a direction selected and standby released, PWM low applies short braking. This carrier lacks adjustable current regulation and a dedicated fault output. Separate protection and fault detection would be required. |

## Pin and timing constraints

The [V3.1 drawing](reference/freenove/FNM0019B-V3.1-controller.pdf) shows
P3 contacts 11 and 12 as D2/PE4/OC3B and D3/PE5/OC3C. These are **candidate**
PWM signals. Check connector orientation, continuity, free disable and fault
pins, and the linked 18-servo build. Preserve radio SPI and CE/CSN, Serial2
diagnostics, servo pins, Timer2 updates and Timer4 deadlines. The
[Servo patch](../firmware/freenove-guard/patches/ServoTimers.patch) retains
Timer3. Predicted Timer5/Timer1 allocation alone cannot reserve Timer3.

The [Guard runtime](../firmware/freenove-guard/avr/guard_runtime.cpp)
masks servo interrupts in `quiesce_outputs_locked()`. That cannot disconnect
a future hardware PWM output or cut AA power. Timer4 can service the watchdog
during a foreground stall. [Stage 4](https://github.com/patchwerks/furbomek/issues/64)
requires independent cutoff and fault evidence with an inert load first.
The [controller baseline](../docs/hardware/controller-baseline.md#head-admission-and-timer-limits)
identifies the later source records. No head installation, motor test,
firmware update or final bill of materials follows from this comparison.

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Separated the recorded route from the proposed head circuit, corrected carrier limits and retired the always-live AA divider.
- 2026-10-28 · Proposed direct drive as the preferred alternative to emulating the yellow deck.
