---
created: 2026-12-31T13:17:48Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Sheet 07 - Freenove V3 chassis reference measurements

Drawing: [07-chassis-reference-measurements.svg](07-chassis-reference-measurements.svg). Source: [unchanged official V3 calibration PDF](reference/freenove/CalibrationGraph-for-V3.pdf), [V3 tutorial](reference/freenove/Tutorial-for-V3.pdf), and [V3.1 controller schematic](reference/freenove/FNM0019B-V3.1-controller.pdf).

## Scale from the original V3 reference

The calibration PDF explicitly provides a **90 mm scale bar**, an A4 100% printing instruction and an outline to which the robot's bottom is aligned. This is the manufacturer's chassis alignment outline, not a dimensioned upper-plate manufacturing drawing, leg span or shipping-box dimension.

Reinspection at a 1500-pixel-wide render gives approximately 455 pixels for the 90 mm scale bar, 572 pixels for the outer chassis width and 581 pixels for its length. Derived dimensions are 90 x 572/455 = **113.1 mm** and 90 x 581/455 = **114.9 mm**. Pixel/line-edge placement and differences between the alignment/bottom outline and fitted top plate prevent precision fabrication claims. Use **approximately 115 x 115 mm**, or a **110-120 mm planning range**, as the body-envelope reference.

The vendor firmware V3 hip coordinates (plus/minus35, plus/minus50) and (plus/minus49, 0) imply 70, 100 and 98 mm spans and corroborate the scale. They are not spare mounting area or a payload rating. The tutorial's orthographic acrylic-plate illustration and assembly views distinguish the parts; the alignment outline must not be silently promoted to an exact upper-deck cut file.

## Estimated mounting space

The owner reports about half the chassis clear and accepts a cathedral shell carved around the back of the Furby head, potentially spanning most of the body except partially covered front corner holes. A rear-half bounding estimate is therefore approximately **115 x 57 mm**. It is not a solid rectangular mounting surface: the actual plate has taper, openings, moving joints and existing hardware.

An approximately 115 mm square contoured shell is a reference-design starting envelope, not a demonstrated installed fit. A battery/driver cradle should attach to fixed structure, with a removable facade that preserves cell removal, head/leg motion, radio antenna clearance and cooling. No additional payload allowance, servo torque rating or installed vertical clearance has been established.

The colored region on [the drawing](07-chassis-reference-measurements.svg)
marks the rear-half assumption. The vendor graph puts the USB end at the
top. This planning sketch places the head side below the rear half for
readability. The perimeter is illustrative. It deliberately omits hole
positions, slots, connector orientation and removable parts. Register those
on the actual upper plate before cutting. Do not transfer leg left/right
labels from a bottom view to a top view.

For example, the [G029 donor](https://cults3d.com/en/3d-model/game/gothic-cathedral-g029) measures about 82 × 128 × 70 mm. At 110 mm length it would be
about 70.5 mm wide. Neither bounding rectangle fits fully within 115 × 57 mm,
even rotated. A contour overlapping the rear of the head, a different donor
or an offset support still needs an actual cavity, access and mass check.
These are comparison dimensions only. See [the physical gate](../docs/hardware/head-integration-plan.md#3-measure-the-head-and-mounting-envelope).

## Revision-specific electrical references

The [sheet 02 connector map](02-onboard-control-electronics.md) follows the V3.1 reference. The installed PCB V3.1 silkscreen is observed in the hardware record. Use the archived **FNM0019B V3.1** schematic. Its two TD1583 bank EN signals are A15/PK7 and A14/PK6, active high with pulldowns. A13 is not a V3.1 servo-bank enable; AO4407 devices belong to battery/protection circuitry. This reference does not prove measured rail decay, backfeed or cutoff timing.

Other official controller revisions remain in [the existing complete Freenove archive](../docs/hardware/vendor/freenove/INDEX.md) for comparison, not as interchangeable installed pin maps. The original archive was pinned before this change; this update makes the applicable files available directly beneath `.schematics/reference/` with hashes and provenance.

## Primary-source pin and archive

Freenove/Freenove_Hexapod_Robot_Kit commit `1596c5ffe07a262fa7dc6d0189de6c2321270278`; root CalibrationGraph_for_V3.pdf and Tutorial_for_V3.pdf; Hardware/FNM0019B_Freenove Crawling Robot Controller V3.1_Schematic.pdf. See [reference manifest](reference/manifest.json) and preserved [vendor license](reference/freenove/LICENSE.txt). The authoritative original PDFs remain unchanged; this sheet's dimensions are derived annotations.

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Separated the lower reference perimeter, owner estimate and physical fit of a contoured cover.
