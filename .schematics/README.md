---
created: 2026-09-12T02:39:56Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Furb-o-Mek hardware drawings

Start with the [controller baseline](../docs/hardware/controller-baseline.md)
and [six review stages](../docs/hardware/head-integration-plan.md). The
November 23 supervised bench run ended with normal DISARM, the robot
reported off by the operator, and the host bridge read-only. **The RF
hold includes telemetry.** No drawing authorizes a connection or movement.

## Sheets

| Sheet | Drawing | Companion note | Use it to find |
|---|---|---|---|
| 01 | [SVG](01-physical-system-blueprint.svg) · [PNG](01-physical-system-blueprint.png) | [Physical system](01-physical-system-blueprint.md) | Three supply contexts, underside bay and six limbs |
| 02 | [SVG](02-onboard-control-electronics.svg) · [PNG](02-onboard-control-electronics.png) | [Controller net map](02-onboard-control-electronics.md) | P1, P2, P3, bank enables and joint order |
| 03 | [SVG](03-head-actuation-control-deck.svg) · [PNG](03-head-actuation-control-deck.png) | [Legacy head circuit](03-head-actuation-control-deck.md) | Four-AA holder, relay board and two active leads |
| 04 | [SVG](04-control-path-blueprint.svg) · [PNG](04-control-path-blueprint.png) | [Command and reply path](04-control-path-blueprint.md) | Brodex, Mac, handheld USB, RF and the return route |
| 05 | [SVG](05-furby-audio-mechanism.svg) | [Audio and coupled motion](05-furby-audio-mechanism.md) | Owner report, 1998-era patent and proposed timing |
| 06 | [SVG](06-eye-camera-integration.svg) | [Camera options](06-eye-camera-integration.md) | External views, proposed insert and long-range limits |
| 07 | [SVG](07-chassis-reference-measurements.svg) | [Chassis envelope](07-chassis-reference-measurements.md) | Scaled bottom outline and estimated clearance |
| 08 | [SVG](08-head-direct-drive.svg) | [Direct head drive](08-head-direct-drive.md) | Proposed independent head branch and shutdown |

[Movement plates](movements/README.md) pair each illustration with nominal
foot targets, test dates and observation limits. The November 21 expressive
image and November 22 mixed image accepted different actions. Foot targets
cannot establish a planted foot, calibrated travel, payload or pose.

## Read the evidence labels

| Label | Meaning |
|---|---|
| Observed or owner report | Visible feature, reported behavior or documented connection on this unit |
| Measured | Quantity with method, operating condition and date in its record |
| Reference | Vendor symbol, software assignment or documented comparison |
| Inferred | Explanation consistent with the observations, pending confirmation |
| Patent-described | One embodiment, with no implied exact-generation match |
| Proposed or TBD | Uninstalled design, unknown fit or outstanding test |

The [photo index](../docs/hardware/evidence/README.md), [hardware observations](../docs/hardware/hardware.json)
and [firmware history](../docs/hardware/firmware.json) distinguish the
installed controller pair from the earlier source in this branch. The
[reference index](reference/README.md) identifies six preserved Freenove
files and external documents by source and hash. See the [drawing conventions](DESIGN.md).

## System boundary

The recorded host route used a USB cable from the Mac to the handheld
electronics. The robot received commands over RF. Responses traveled back
through the same bridge. The robot's separate ESP-01 handled diagnostics.
The existing legacy yellow box supplies the head through two wires and has
no established digital link to the Mega.

The proposed autonomous design would reuse the radio pair and existing Mega
after qualification. A protected onboard H-bridge would switch the separate
AA supply locally. Neither controller would tether the robot. This requires
an independent head-only admission path and local hardware shutdown. The
existing chassis ARM can energize the leg banks during preflight. Do not
connect the head leads to MCU pins or infer feedback from a completion reply.

## Source and publication history

The earlier generated sheets 01–04 used these operator-supplied views.
The current SVG sources replace their inferred electrical artwork. The four
corresponding PNGs are exports of the vectors, retained for existing links.

| Sheet | Original photograph references |
|---|---|
| 01 | IMG_5171, IMG_5174, IMG_5175 |
| 02 | IMG_5179, IMG_5180, IMG_5187 |
| 03 | IMG_5527, IMG_5529, IMG_5542, IMG_5543, IMG_5544 and six owner-traced views |
| 04 | IMG_5531, IMG_5533, IMG_5538, IMG_5174 |

These identifiers describe input material. The separate hardware evidence
directory contains only the selected, reviewed set. No new photographs
or capture files accompany this change. Keep raw files private, exclude
human features and reflections, and follow the
[media review procedure](../docs/hardware/evidence/README.md) before any
publication. The movement illustration history is in the [prompt log](movements/prompts.md).

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Indexed the eight revised source diagrams and separated observed transport from proposed head control.
