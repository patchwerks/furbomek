---
created: 2026-09-22T00:00:17Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Sheet 01 — Physical system

[Open the vector drawing](01-physical-system-blueprint.svg) · [PNG export](01-physical-system-blueprint.png) · [Index](README.md)

The face points up in the locator and left in the side view. The joint symbols
show how many actuators there are. They do not locate pivots for drilling or
assign limb numbers to camera left and right. See the [logical map](02-onboard-control-electronics.md)
for controller assignments.

## Body and power sources

| Assembly | Evidence | Limit |
|---|---|---|
| Six legs and 18 servo channels | The [chassis](../docs/hardware/evidence/2026-10-15/robot-usb-and-chassis.jpg) and [controller overview](../docs/hardware/evidence/2026-10-15/robot-controller-overview.jpg) match the Freenove platform. | Model, torque, range and payload for the installed servos remain open. The [reported rear-right extension](../docs/hardware/hardware.json) applies only to the tested ARM/Active sequence. |
| 01 · Body | The dual-cell holder is **under** the chassis. The [V3 guide](reference/freenove/AboutBattery-for-V3.pdf) specifies two 18650 cells. | Exact fitted cells, capacity, protection, rail voltages and load margins need physical evidence. The cells charge separately. Body USB is a separate power path during service. |
| 02 · Host-side handheld | The [shield and battery](../docs/hardware/evidence/2026-10-15/remote-shield-overview.jpg) and [USB connection](../docs/hardware/evidence/2026-10-15/remote-usb-overview.jpg) belong to the handheld. Its lower board is V4.1. | The November chain used USB data. The photograph cannot establish the active supply or power sharing during that test. No handheld power wire reaches the robot. |
| 03 · Head | The owner reports four AAs in the black holder feeding the yellow PCB. A two-conductor lead leaves the PCB for the head. | This is the [legacy arrangement](03-head-actuation-control-deck.md). Moving the holder aboard is [proposed](08-head-direct-drive.md). |
| Face and audio | One mechanism moves the eyes, ears and beak together. The owner reports a Bluetooth speaker under the head. | Factory generation, feedback, internal motor termination and speaker hardware remain unknown. The [patent comparison](05-furby-audio-mechanism.md) cannot establish those details. |

## Placement and clearance

The [head-up view](01-physical-system-blueprint.svg) follows the relative radio
positions in the photographs. The [side section](01-physical-system-blueprint.svg)
shows vertical order only. Neither is a CAD template. P1 and P2 share the
chassis controller but serve different paths. The [radio hold](../docs/hardware/controller-baseline.md#radio-hold)
includes telemetry.

The [calibration outline](07-chassis-reference-measurements.md) is approximately
113 × 115 mm. A reference bottom alignment outline provides no fastener
coordinates for the modified upper plate. Before fitting anything, establish
pack mass, height, usable surface, connector access, antenna clearance,
head/leg/cable sweep, cooling, balance and independent power isolation.
Keep an optional removable facade independent of the battery cradle.
Test representative mass before committing to a print. No enclosure is
qualified by the drawings.

[Manufacturer kit](https://store.freenove.com/products/fnk0031) · [Component list](https://docs.freenove.com/projects/fnk0031/en/latest/fnk0031/codes/tutorial/List.html) · [Stage 3 measurements](../docs/hardware/head-integration-plan.md#3-measure-the-head-and-mounting-envelope)

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Moved the cell bay below the deck and separated the three supply contexts.
