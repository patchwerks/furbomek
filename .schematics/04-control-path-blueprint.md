---
created: 2026-09-22T00:00:17Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Sheet 04 — Command and reply path

[Open the vector drawing](04-control-path-blueprint.svg) · [PNG export](04-control-path-blueprint.png) · [Controller baseline](../docs/hardware/controller-baseline.md)

## Observed on November 23, 2026

| Boundary | Command path | Return and limits |
|---|---|---|
| Brodex → Mac | The Hermes MCP adapter on Brodex sent a bounded JSON request over an SSH-forwarded Unix socket to the Mac service. The Mac held local bench admission. | The adapter returned a structured result. A host allowlist alone cannot determine the installed firmware. |
| Mac → handheld | USB serial reached the ATmega328P under the Smart Car Remote Shield. | The handheld validated and re-encoded framed commands. Its USB cable ended at the host-side bridge. |
| Handheld → robot | Radio reached P1 on the V3.1 controller. The Mega performed local command and deadline checks. | Acknowledgements and status returned by radio and USB. The body USB cable was absent. An acknowledgement alone cannot prove travel or electrical cutoff. |
| Robot → legs | The chassis ARM path stages the two [servo banks](02-onboard-control-electronics.md#servo-banks). | Normal completion verified DISARM. An emergency STOP latches a fault and requires deliberate recovery. |

**The supervised window closed.** The owner confirmed power off and the Mac
held the handheld read-only. Do not transmit, including for telemetry, until
the [RF hold](../docs/hardware/controller-baseline.md#radio-hold) is resolved.
The source selects channel 125. Its nominal frequency is a calculation,
not a measured emission. Packet validation and sequence ordering alone do
not establish RF authentication or exclusive Hermes authority.

## Independent interfaces

- P2 carries the ESP-01. The guarded [diagnostic path](../firmware/freenove-guard/src/esp_diag.cpp)
  handles echo and chassis voltage only. The earlier [stock Wi-Fi result](../docs/operations/robot-wireless.md)
  does not authorize or demonstrate guarded Wi-Fi motion.
- P4 is the separate body USB maintenance path. The [wired procedure](../docs/operations/robot-wired-maintenance.md)
  governs any reset or readback. Power and USB ownership must be established
  afresh. A stale or replaced bridge requires renewed preparation.
- The [yellow deck](03-head-actuation-control-deck.md) drives the separate head
  circuit. There is no demonstrated connection from the robot Mega to that
  deck. Human controls are absent from the proposed autonomous path.
- The [two-phase turn](movements/turns.md) used one ARM and one final DISARM.
  The mixed firmware rejects plain forward, sleep and the three older
  expressive IDs. Its forward **preset** was a separate action.

## Proposed head-only route

The [direct drive design](08-head-direct-drive.md) reuses the radio transport,
subject to qualification. The head needs its own compatible command family,
preflight, acknowledgement, interruption and fault states. Neither the Mac
ARM-only admission check nor the regular action ARM may run on this path.
Both would enable leg power before the action-specific decision. Preserve a
separate AA supply, a dedicated hardware disable and a physical cutoff.

| Event | Required result before accepting head control |
|---|---|
| Wrong build, stale sequence, illegal command or duplicate | Reject before power and never extend a previous movement. |
| Process, interface, radio or heartbeat loss | Bound motion locally, disconnect PWM and disable the driver. |
| Reset, brownout or AA power restoration | Keep both directions inactive and discard any old gesture. |
| Reversal or jam | Enforce a safe transition, bounded drive and latched shutdown where required. |
| STOP during any session | Stop regardless of ownership. Verify the acknowledgement reaches the requester on the matched pair. |
| OBS or video loss | Perception cannot grant motion or replace the local stop path. |

The [firmware ledger](../docs/hardware/firmware.json) pins the mixed and
handheld applications and Mac turn revision. The [bench synthesis](../docs/hardware/controller-baseline.md#supervised-motion)
separates source inspection, reported movements and unverified capabilities.
Do not substitute this branch's earlier implementation for the tested pair.
[Issue 9](https://github.com/patchwerks/furbomek/issues/9) remains open for
physical STOP routing. No unattended permission follows from these drawings.

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Traced the bidirectional host bridge and split the chassis, diagnostics and future head routes.
