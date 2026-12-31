# Sheet 08 - Direct onboard head drive

Drawing: [08-head-direct-drive.svg](08-head-direct-drive.svg). Decision dated 2026-10-28; proposed, not installed. Supersedes button emulation as the preferred path in sheet 03 and the older PNGs.

## What changed

The owner confirms two active wires from controller to head, coupled eyes/ears/beak motion, and four AA cells supplying the external controller. The traced photographs support interpreting the two wires as motor-drive conductors. The old yellow PCB already supplied reversal and speed control. Original Furby-generation identification is not needed for basic motor control; the observed circuit is enough to select a DC H-bridge architecture.

Reuse the robot-mounted ATmega2560/radio and existing four-AA holder. Put the AA holder and new driver aboard the chassis. The cathedral is an optional removable cover, with a separate nonconductive battery/driver cradle. Do not require buying another MCU, another radio, a head USB bridge, an optocoupler/button-emulator board, a digital potentiometer or a factory speech-chip interface for this path.

## Proposed circuit boundary

| Connection | Role |
|---|---|
| Existing AA holder positive through selected fuse/disconnect to driver motor supply | Motor power; final fuse rating depends on current/wire qualification |
| AA negative, driver ground, verified Mega logic ground | Shared reference for this non-isolated interface |
| Driver motor outputs to existing two motor leads | Reversible motor power; neither motor lead is permanently ground during reversal |
| Mega logic outputs to driver direction/PWM and dedicated disable | Low-current control only; no motor current through GPIO or thin logic jumpers |
| Chassis regulated logic rail to TB6612 VCC, if that carrier is chosen | Logic power only, separate from its motor supply |

Head AA positive is not connected to the chassis battery positive. Preserve the existing head supply arrangement initially. Wiring polarity, levels, supply under load and fault behavior must be checked before connection; this document is not an authorized live pin-by-pin wiring instruction.

## Carrier choices and procurement

- **Preferred controlled prototype:** Adafruit DRV8833 #3297, 2.7-10.8 V motor supply, nominal 1 A/channel current limiting installed, SLP default low. The current threshold is not proof of motor-safe continuous duty or sufficient startup torque. [Manufacturer carrier guide](https://cdn-learn.adafruit.com/downloads/pdf/adafruit-drv8833-dc-stepper-motor-driver-breakout-board.pdf), [TI datasheet](https://www.ti.com/lit/ds/symlink/drv8833.pdf), [manufacturer pinouts](https://learn.adafruit.com/adafruit-drv8833-dc-stepper-motor-driver-breakout-board/pinouts).
- **Amazon-stocked alternative:** genuine Adafruit TB6612 #2448. The manufacturer specifies 4.5-13.5 V motor supply, separate logic VCC and an onboard 10 kOhm STBY pull-up. It has no adjustable motor-current regulator. Add a 1 kOhm STBY-to-ground resistor to overcome that pull-up while the MCU is high-impedance: nominal idle voltage 5 x 1/(10+1) = 0.45 V. An enabled 5 V GPIO then sources approximately 5 mA through the pulldown. Verify levels on the actual board and include a default-low firmware output. This is an engineering proposal, not measured acceptance. [Manufacturer pinouts](https://learn.adafruit.com/adafruit-tb6612-h-bridge-dc-stepper-motor-driver-breakout/pinouts).
- A monitored AA supply is particularly important for the TB6612 operating range. A resistor-kit divider such as three 10 kOhm resistors in series above one 10 kOhm resistor below (one-quarter scale) is a proposed sense path, not a qualified pin map; recheck the board's external analog reference, gain and ADC assignment before use. The existing chassis supply reading does not measure this separate AA pack.

Neither carrier is a final qualified component before actual motor/supply/current/duty checks. A fuse protects supply wiring; it does not replace motor-current regulation or a jam timeout. Generic marketplace DRV8833 modules are not established equivalents of the Adafruit carrier.

## How Hermes gains the capability

1. Add a named MCP head-action tool to the existing embodiment gateway, with preset bounded gestures rather than arbitrary GPIO/PWM/serial access. Tool names such as `robot_perform_head_action` here are proposed interfaces, not commands that currently exist.
2. The host adapter encodes the new action/version into the existing USB handheld bridge and RF protocol. No head-to-handheld cable is added. The handheld remains a PC-side radio bridge; no person operates its controls for this capability.
3. The robot's Mega receives and validates the action, uses local PWM to set speed and direction, and stops/disables it at local completion, expiry, STOP or fault.
4. Add completion/state replies so Hermes can distinguish accepted, completed, timed-out and faulted requests. Head-only requests must not energize the leg banks through the existing chassis ARM path.

Current software exposes eight qualified chassis actions only. Buying/soldering the board alone does not add a Hermes head tool. No head action was implemented, flashed or tested by this documentation change.

## Timer and STOP implementation details

V3.1 P3 reference nets include D2/OC3B and D3/OC3C (Timer3), A0/A1, Serial3 and I2C. Treat connector orientation, continuity and unused-pin claims as installation checks. The current Servo patch retains Timer3, so reserve it explicitly after checking the pinned Servo allocation for eighteen servos. Do not alter Timer4's deadline/watchdog ownership.

`firmware/freenove-guard/avr/guard_runtime.cpp::quiesce_outputs_locked()` masks servo interrupts and leg outputs. That does not clear a new hardware PWM compare-output connection or turn off the independent AA pack. Extend every normal DISARM, STOP, fault, expiry, boot/reset and brownout path to disable the driver, disconnect PWM, force inactive levels and clear head state. Cover reset/bootloader intervals with hardware default-off bias. Preserve independent head-power disconnection.

## Acceptance boundary

Required checks are actual loaded supply/motor voltage, reliable starting through required cam positions, current/duty/temperature, stop-before-reverse behavior, bounded jam/expiry behavior, reset/link/host-loss shutdown and radio/Mega stability. Use controlled characterization; a prolonged uncontrolled stall is not required just to obtain a number. The original buttons' truth table, legacy USB protocol and potentiometer topology are not prerequisites when replacing their board.

The bridge provides coupled movement and speed, not independent eye/ear/beak control or position feedback. Accurate repeatable poses and speech synchronization remain a separate feedback/timing qualification.
