---
created: 2026-12-31T13:17:48Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Hardware evidence navigation

Read README.md, sheets 07/08 and reference/README.md first. The preferred head path is existing Mega/RF -> onboard H-bridge -> two active leads with unverified termination, with the existing four-AA holder onboard. This is a proposed path, subject to RF clearance and electrical qualification. A second MCU, another radio and legacy-button emulation are not assumed. The cathedral is optional.

Preserve PDFs unchanged; update reference/manifest.json and MANIFEST.sha256 for additions. Distinguish installed V3.1 references, proposed driver data and unconfirmed Furby patent-family comparisons. Never label an original patent an exact schematic of the modified head.

Read DESIGN.md before SVG changes. Chassis dimensions are approximate source-derived planning envelopes, not actual drilled-hole coordinates or payload ratings. Record new facts in docs/hardware/hardware.json. Planning changes do not alter installed firmware identity or establish deployment.

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Explicitly preserved the unverified load and the radio hold.
