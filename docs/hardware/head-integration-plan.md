---
created: 2026-12-31T07:53:00Z
branch: work/61-robot-evidence
author: patchWERKS / Codex
status: active
---
# From bench evidence to untethered head motion

The target is a bounded facial gesture requested by Hermes. The robot carries
the head driver and power source. The existing host-side USB radio bridge
communicates with the robot over the air. No operating cable reaches the
robot, and no person needs to operate the handheld or the yellow deck.

[PLAN.md](../../PLAN.md) owns the architecture. The six issues below own
delivery status. Each stage ends with a reviewed commit, passing checks,
owner review and a verified merge to the default branch before the next
stage starts. A documentation merge never authorizes power, RF, USB, a
firmware write or an unattended run.

## 1. Establish the controller pair and recovery limits

[Issue 61](https://github.com/patchwerks/furbomek/issues/61) · Offline

- Reconcile the dated deployment and handoff in [firmware.json](firmware.json)
  and [hardware.json](hardware.json). Separate release files, full readbacks,
  original backups, candidates and changes made only on the host.
- Exclude invalid handheld EEPROM captures from restoration. Preserve the
  verified Mega calibration. Retire any instruction to flash the October
  candidate over later builds. Record missing cross-ingress tests under
  [issue 9](https://github.com/patchwerks/furbomek/issues/9).
- Check that all operational entrypoints use the same pair, acknowledge the
  source mismatch and grant no power or motion authority. Verify the records
  against the source evidence and fail the check on a stale pair.

## 2. Replace misleading drawings and labels

[Issue 62](https://github.com/patchwerks/furbomek/issues/62) · Offline

- Reconcile [PR 58](https://github.com/patchwerks/furbomek/pull/58) and
  [PR 60](https://github.com/patchwerks/furbomek/pull/60) with published main.
  Preserve verified source hashes and licenses. Recheck the reviewed media
  list against the final tree, including the ten movement plates.
- Correct sheets 01–04 on the drawings themselves. Show the underside chassis
  bay, separate head supply, two radio modules, V3.1 socket geometry, three
  separate power sources, host USB link, RF replies and the legacy head path.
  Provide the V3.1 reference pin and bank map with orientation and test status.
- Identify the Bluetooth speaker and external cameras separately from proposed
  speech timing and eye-camera work. Keep patent mechanisms illustrative.
  Reconcile the two-phase turn labels, leg orientation, pose data and firmware
  versions. Distinguish a foot target from measured travel.
- Render every changed sheet, inspect arrows and connector counts against the
  originals, and validate companion notes, links and hashes. Replace synthetic
  electrical details with source-derived diagrams. Keep raw captures private.
  Discard frames showing people, reflections of people or identifying features
  before retaining any hardware-only evidence. Do not publish source photos
  from this work without explicit review and release.

## 3. Measure the head and mounting envelope

[Issue 63](https://github.com/patchwerks/furbomek/issues/63) · Physical gate ·
[Inspection and measurement record](head-measurements.md)

**Open, 2027-01-02.** External routing is documented. Both internal endpoints,
the isolated load and the actual mounting envelope remain unverified. Keep
Stage 4 on hold until the physical record is reviewed and accepted.

- Start unpowered. Trace only the two active leads, confirm whether a motor or
  electronics terminate them, document the holder, chemistry and cell wiring,
  and check clearances. Use existing photographs first. An extra connector
  alone does not establish an additional active control path.
- With the original head system isolated from the chassis and suitable bench
  instruments available, characterize its loaded supply and differential
  output, polarity, drive waveform, startup peak and duration, running current,
  hardest cam position, stopping and heating. Record the method, units, range,
  uncertainty and failure limits. Avoid a forced stall. A meter alone cannot
  establish fast peaks. Never ground an unknown bridge output through a scope.
- Measure the actual upper deck, pack, access, holes, cable and moving-part
  envelopes, clearance around both antennas, mass and balance. Keep the
  calibration chart's bottom outline separate from usable mounting space.
  Use a light mock-up before a fitted print. Retain a removable insulating
  cradle independent of any ornamental shell.
- If the pair does not directly drive a compatible motor, stop the direct-drive
  branch and reassess the existing board under
  [issue 10](https://github.com/patchwerks/furbomek/issues/10).
  Do not require legacy USB discovery or button emulation for direct drive.

## 4. Qualify head power and shutdown

[Issue 64](https://github.com/patchwerks/furbomek/issues/64) · Design and controlled bench gate

- Before any transmission, resolve the [radio hold](controller-baseline.md#radio-hold)
  for the installed modules and jurisdiction. Repeat communication, link-loss
  and STOP qualification on any revised pair.
- Compare one appropriate current-limited driver against measured startup and
  duty. Document the switch truth table, coast versus braking, reversal delay,
  disable and fault bias, grounding, motor return, supply bypass, wire gauge,
  connector, protective fuse and independent actuator-power disconnect.
  Keep the two battery positives separate. Reject an always-live divider into
  an unpowered MCU. Include short-circuit, stuck mechanism and restart cases.
- Verify P3 orientation and continuity, pin conflicts and timer allocation for
  the actual 18-servo build. Preserve the servo timers, update service and
  deadline watchdog. Test the driver with an inert load first, including all
  orders of USB, chassis power and AA removal or restoration. Confirm no
  backfeed, default-off, no automatic restart, fault latching and measured
  cutoff independent of the host. Record what remains untested.
- If prototype parts are needed, identify the minimum bench sample and cost
  after measurements for separate approval. Borrow or reuse suitable gear.
  This stage does not depend on purchasing the entire final basket.

## 5. Prove the Hermes control path

[Issue 65](https://github.com/patchwerks/furbomek/issues/65) · Software first, then physical acceptance

- Start from the reconciled source revisions. Add contract tests before
  hardware. Check host, handheld and Mega capabilities and version before
  arming. Use a distinct head command family and preset gestures. Cover old
  firmware, unknown commands and ID collisions. Exclude alternate motion
  authority while keeping STOP unconditional.
- Separate head admission and preflight from leg ARM. Verify both leg enables
  stay inactive throughout a head request. Implement local time limits, fault
  handling, interruption and explicit driver disable even when hardware PWM
  is running. Require fresh admission after resets and power loss.
- Exercise simulated and native wire boundaries, USB bridge validation,
  message loss and duplication, stale acknowledgements, deadline expiry,
  reset, client failure, normal DISARM and emergency STOP. Preserve and test
  the existing leg path. No raw pin, motor duty or reset access for Hermes.
- Under separately authorized maintenance, verify artifact identities and
  recovery, then motor-off behavior and electrical outputs. Proceed to
  supervised physical motion only with support and an independent cutoff.
  Correlate actual motion with receipts. Timed coupled movement cannot certify
  a pose or speech sync. Defer combined gait, long-range operation and
  unattended control until separately qualified.

## 6. Publish the qualified budget

[Issue 66](https://github.com/patchwerks/furbomek/issues/66) · Procurement review

Reconcile [FUNDING.md](../../FUNDING.md) and the head BOM. List verified reuse,
bench access, permanently installed parts and optional facade separately.
Include direct product links, quantities, exact carrier variants, access dates,
availability, tax, shipping and outstanding costs. Recompute every subtotal.
Exclude addresses, store locations and account details. Order nothing through
this workflow. No final driver, fuse or shell is selected by a historic price.
