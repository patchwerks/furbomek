---
created: 2026-09-22T00:00:17Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Sheet 06 — External cameras and proposed head insert

[Open the drawing](06-eye-camera-integration.svg) · [Camera baseline](../PLAN.md#26-camera-baseline-and-staged-range-goal) · [Controller handoff](../docs/hardware/controller-baseline.md)

## A / External view

**Operator-reported.** The Logitech webcam is on the Mac and the Kinect is
on Brodex for this phase. The near-term design uses an external webcam for
the OBS view [201–202]. That keeps the camera accessible for calibration and
cooling, but the robot can leave the frame and the view is external to the
robot. Confirm camera identity, host ownership and the selected input before
any separately authorized capture. No live feed, perception service or public
stream is verified by this sheet.

| Evidence | What it establishes |
|---|---|
| [Brodex recording, 2026-10-14](../docs/operations/kinect2-host.md) | Kinect v2 frames passed through libfreenect2 and Godot to a private OBS recording. This demonstrates the historical Kinect path only. |
| [Bench observations, 2026-10-16](../docs/hardware/hardware.json) | The record identifies a Kinect front view and a Logitech C930e side image. The Kinect capture process reported a shutdown failure. Neither observation establishes continuous coverage or the current Mac webcam model. |
| [Visual-effects experiment](../docs/research/linux-live-visuals-touchdesigner-alternatives-2026-10-01.md) | C922x is a separate RGB test target. Keep this model distinct from the bench C930e. The current Mac webcam model remains unverified. |
| [Supervised handoff, 2026-11-23](../docs/hardware/controller-baseline.md) | Private capture had stopped. Current connections and process state are unknown. |

## B / Reversible insert proposal

The [embedded-camera plan](../PLAN.md#66-embedded-and-long-range-camera-staging)
starts with one fixed camera in a removable fixture. Retain the external view
as a fallback. No camera has demonstrated fit in this head.

| Option | Potential benefit | Evidence still needed |
|---|---|---|
| Forehead [211] | Fixed view away from the moving eye | Cavity depth, shell curvature, focus and cable route |
| Eye [212] | View through an existing opening | Aperture, eyelid and eye-bar clearance, blur, cable fatigue and appearance |
| Stereo or moving eyes [213] | Additional viewpoints or depth cues | Deferred until the fixed trial passes. Assess alignment, calibration, synchronization, heat, mass, bandwidth and linkage loads. |

**Reference dimensions [214].** Raspberry Pi lists its [standard Camera
Module 3](https://www.raspberrypi.com/products/camera-module-3/) at
**25 × 24 × 11.5 mm**. The Wide version is 12.4 mm high. The drawing shows
the standard module envelope only. The head opening, space behind the lens,
ribbon bend and mounting allowance remain unmeasured. No module, encoder or
mount has been selected.

Before cutting, gluing or altering a linkage, a separately approved fixture
trial would need to establish all of the following.

1. Document the head generation where possible and the full mechanism sweep
   with power isolated. Measure aperture, lens offset, cavity dimensions,
   lid and eye-bar travel, gear and cam clearance and cable exit radius.
2. Try a removable dummy volume and lens target. Check field of view, focus,
   vignetting, reflections, fur occlusion and appearance at every position.
3. Demonstrate full-cycle clearance and strain relief without altering the
   original linkage. Record mass, balance, vibration, blur, heat and power.
4. Compare actual interfaces, availability, encoding delay, throughput and
   dropped frames. Preserve the motion watchdog through any video brownout.

## C / Range and radio limits

**Goal only [221–222].** The desired 1–3 mile link depends on the endpoints
and the site. There is no measured range or permission to transmit. The
existing [controller radio hold](../docs/hardware/controller-baseline.md#radio-hold)
also applies to tests that could transmit during boot or telemetry.

Before selecting a long-range radio, document jurisdiction, permitted
frequencies, bandwidth, radiated power, DFS or coordination requirements,
antenna heights, terrain, line of sight, Fresnel clearance and link budget.
Account for encryption, interference, weather and a safe recovery area.
[47 CFR Part 15 Subpart E](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-E)
is a US reference for U-NII devices. The actual equipment, site and intended
use require their own review, including any public-space or beyond-sight use.

After clearance and separate authorization, staged site trials would
measure throughput, packet loss, jitter, video quality, glass-to-glass delay,
control round-trip time, reconnect behavior and stop distance after forced
loss. Retain the site survey and measurements with the test conditions.

## D / Video and control are independent

A proposed onboard encoder could send H.264 over a private IP link. See
[RFC 6184](https://www.rfc-editor.org/rfc/rfc6184) for RTP payloads and
[RFC 8834](https://www.rfc-editor.org/rfc/rfc8834) for WebRTC media.
Timestamp frames and drop stale data from bounded buffers [232].

The robot must enforce command expiry and the control watchdog locally
[231–233]. A video failure may prompt a safe-state request, but no video
frame can extend a command or substitute for local STOP. This is a design
requirement. The drawing grants no camera, radio or motion authorization.

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Distinguished reported host placement from earlier captures and the C922x experiment. Kept camera fit and range unqualified.
