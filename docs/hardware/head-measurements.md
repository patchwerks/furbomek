---
created: 2027-01-02T03:07:00Z
branch: work/63-head-measurements
author: patchWERKS / Codex
status: active
---
# Head and mounting inspection

**Stage 3 is open.** [Issue 63](https://github.com/patchwerks/furbomek/issues/63)
requires a physical trace and measurements. The [record](head-measurements.json)
contains no instrument readings or installation approval. No robot, radio,
USB, controller or head power was accessed for this review.

## How far the evidence goes

| Path | Evidence | Limit |
|---|---|---|
| Holder → yellow deck | Owner identifies four AAs in the black holder. Traced views 3–5 show one pair from the holder to the board. | Cell type, arrangement, polarity and voltage under load are unknown. Relay markings do not rate the head. |
| Deck → head | Views 1–2 show two clip contacts and the mating pair. Views 3–5 show a second pair exiting the deck. The owner reports one active pair and coupled eye, ear and beak motion with variable speed. | The pictures stop outside the mechanism. Neither lead has been traced to its internal endpoint. Reversal and pulse modulation are hypotheses. |
| Chassis → mount | [Sheet 07](../../.schematics/07-chassis-reference-measurements.md) derives approximately 113.1 × 114.9 mm from the vendor calibration outline. | The outline locates the bottom. The head, antennas, holes and wire loops occupy the upper deck. Dividing the outline in half cannot give usable area. |

The photo index and relay details are in [sheet 03](../../.schematics/03-head-actuation-control-deck.md).
The [onboard bridge](../../.schematics/08-head-direct-drive.md) remains a
proposal. A cable to the yellow deck and manual operation are excluded from
the runtime design.

## Inspection order and stop conditions

1. **Unpowered trace.** Keep the [radio hold](controller-baseline.md#radio-hold)
   in force. With energy sources and the external controller disconnected,
   mark the two head contacts A and B using a recorded view and orientation.
   Record each path separately, including joints, connectors and any board
   between contact and endpoint. Check the holder, its markings, cell labels,
   contact layout and wire condition separately. Leave a hidden endpoint
   unanswered. A resistance reading alone cannot identify the load.
2. **Decide whether to continue.** Use `motor` only for a traced direct pair.
   This establishes topology alone. Electronics, another load or an
   incompatible motor stops direct drive. Record the finding and return to
   [issue 10](https://github.com/patchwerks/furbomek/issues/10). No probing of
   chassis pins or connection of either lead to a robot supply is part of this stage.
3. **Isolated characterization, pending a separate bench session.** Require
   the complete unpowered record, suitable instruments, an independent
   cutoff and defined abort limits first. Keep the original head supply and
   controller isolated from the chassis. Record loaded supply separately
   from signed A minus B at the load, direction, waveform, duty and timing
   for each observed condition. Never assume B is ground. Use a suitably
   rated differential or isolated measurement system and preserve protective
   earth, following the [Tektronix measurement guide](https://www.tek.com/en/datasheet/floating-measurements-selection-guide).
   Capture startup current and duration together, running current and the
   hardest naturally encountered cam position. Record cycle time, coast or
   braking, stopping time, trial length, ambient and peak temperatures and
   measurement points. Stop on binding, unexpected behavior, heating or
   instrument overload. No forced stall or guessed limit. A slow meter reading
   cannot substitute for a time-resolved peak.
4. **Mounting, independent of power.** Identify a repeatable upper-deck datum,
   axes and hole centers. Measure the actual free profile and overhead space.
   Check the loaded holder, insulation, carrier and wiring as a removable
   mock-up with the proposed shell separate. Record access for cell removal,
   connectors and cutoff. Record minimum gaps at both antennas, head, leg
   joints and cable loops. A static gap does not prove clearance through a
   sweep. Leave unobserved sweeps unresolved. Do not force joints or move
   the robot for this inspection. Weigh the pack with cells and the complete
   added assembly separately. Record balance and supported payload evidence
   before calculating margin as payload limit minus total added mass.

## Recording evidence

Use the [JSON record](head-measurements.json) and its
[field and unit checks](tests/head-measurements.test.mjs). Keep missing entries
as `null`. A measured zero is a result. Use a dated, non-identifying trial
reference as `source`. Keep raw photos, recordings and device identifiers
private. Preserve individual trial records when summarizing multiple conditions.

- Each observation has `status` set to `observed`, a text `value`, ISO
  `date`, `source`, `method`, `conditions`, `uncertainty` and `failure_limits`.
  Termination uses `motor`, `electronics`, `other` or `incompatible_motor`.
- A `measured` entry uses the same provenance, numeric value and absolute
  uncertainty, a unit and instrument `range` as [low, high]. Waveform and
  startup entries also require `capture.sample_rate_hz` and `capture.bandwidth_hz`.
  Match the peak and duration to the same capture. State the reference and
  statistic for each voltage, current and thermal value.
- Record `setup.chassis_isolated` as true and `setup.forced_stall` as false
  only when observed. Update the date and [hardware record](hardware.json)
  with new evidence. Keep the [firmware record](firmware.json) distinct from
  any future build or write.

Run `node --test docs/hardware/tests/*.test.mjs` from the repository root.
The checks exercise synthetic data and enforce the current hold. They cannot
certify a motor, waveform, safe duty, payload or fit. Changing that hold
requires review of actual evidence against the [stage criteria](head-integration-plan.md#3-measure-the-head-and-mounting-envelope).
No driver, fuse, final mount or firmware action follows from this record.

## Changelog

- 2027-01-02 · Opened the evidence record with the external trace and the limits of the reference geometry. No device state changed.
