---
created: 2026-12-31T08:01:00Z
branch: work/61-robot-evidence
author: patchWERKS / Codex
status: active
---
# Controller baseline and recovery limits

**Last documented physical handoff, November 23, 2026.** The operator
confirmed power off with robot USB disconnected. The Mac held the handheld in
read-only mode and stopped private capture. The final turn reported normal
DISARM. Present power, connectivity, profile settings and software in memory
are unknown. No admission transfers to another session. The
[radio hold](#radio-hold) applies before even a telemetry test using RF.

[firmware.json](firmware.json) owns the last verified controller pair in
`active_deployment`. [hardware.json](hardware.json) references its ID in
`current_control_state`. The records preserve observations. Neither is executable
configuration. This checkout's gateway and Guard source do not reproduce the
later pair. Do not install a build from this checkout to reconcile paperwork.

## Controller history

| Board | Last application installation | Application bytes | HEX SHA-256 prefix | Full flash SHA-256 prefix |
|---|---|---:|---|---|
| FNM0019B V3.1 / ATmega2560 | Nov 22, mixed tabletop | 62,762 | `627d1337509c` | `dac79b546998` |
| Handheld V4.1 / ATmega328P | Nov 21, three-cycle bench | 15,504 | `a4e44332ff9f` | `b5e2afe50d91` |

HEX identifies a release file. Full flash covers all device bytes including
data outside the application. Compare like representations. Full SHA-256
values, source commits, flags and verification dates are in the record.
The handheld remained in place during the final Mega-only change. Its last
full readback is from the preceding paired installation.

| Checkpoint | What changed | Evidence boundary |
|---|---|---|
| Oct 15–17 | Original images preserved. Application-only recovery demonstrated. The repeatable supported pair later used `09157b7d` / `0aada2dd`. | Forty motor-off cycles, eight supervised actions and emergency STOP. After operator-confirmed power off, deliberate DTR reset returned BOOT. The rear-right extension report is limited to [the earlier ARM/Active method](hardware.json). |
| Oct 18 | Native tests covered STOP ACK routing to the requester even with a different owner. | [Software-only candidate](../operations/robot-stop-ack-2026-10-18.md) `7961cd3c` is archived. Its deployment instruction is obsolete. |
| Nov 20–21 | Paired expressive build, then two Mega revisions. The larger-gesture pair was `07f2e714` / `840934a2`. | [First expressive readback](https://github.com/patchwerks/furbomek/blob/fe8da86417353efd748c4b0b75219cbf4305560d/docs/operations/macos-expressive-firmware-2026-11-20.md#L15-L31), [reduced preflight](https://github.com/patchwerks/furbomek/blob/fe8da86417353efd748c4b0b75219cbf4305560d/docs/operations/macos-expressive-motion-r2-2026-11-21.md) and [larger gestures](https://github.com/patchwerks/furbomek/blob/fe8da86417353efd748c4b0b75219cbf4305560d/docs/operations/macos-expressive-gesture-tempo-2026-11-21.md). |
| Nov 21 | Joint probes, wider probes, Mega height-return correction, paired hold/step and paired three-cycle builds. | [Joint bench record](https://github.com/patchwerks/furbomek/blob/86905804f6245f4995b7c7e56d105125b45c8983/docs/operations/robot-joint-bench-2026-11-21.md) lists successive readbacks. An initial three-cycle Mega read timed out twice and showed four discrepancies. An independent repeat matched all expected bytes without a corrective write. |
| Nov 22 | Mega-only application update from `0411712`. The three-cycle handheld was retained. | Before the write, full flash matched the preceding Mega image `623fd9ccb1d3`. AVRDUDE 7.1 verified the application. A separate read verified the entire new application, all other flash bytes and the full calibration EEPROM. After reopening a stale handheld handle, RF reported BOOT, idle, fault 0 with physical power off. |
| Nov 23 | Mac corrected stale USB handling and changed turn requests to two phases. | No application write during either supervised motion series. Source IDs below identify the local development records. |

### Provenance of later records

The following commit IDs identify inspected local snapshots. Some were ahead
of published development refs at review. A clean clone may not contain them.
They are provenance for the observations above, never firmware download links.

| Source | Revision and location |
|---|---|
| Mixed Mega | `041171243cbd2a0605279cb9ea1d2eaf05453c7d`, `firmware/freenove-guard`, built with `--mixed-tabletop` |
| Installation record | `f98c97c2d99ad95c69388a491dc6a50d8fa5e8e3`, `docs/hardware/firmware.json`, field `mixed_tabletop_candidate` and Nov 22 history entry |
| Motion and turn records | `27554fa01b17f6bc38ab09a1a81cf4a127e0dba7` and `1414aa3fa91fd88a39c8c9c93d89dc6d77718559`, `docs/operations/robot-joint-bench-2026-11-21.md`, lines 423–516 at the latter revision |
| Mac edge | `c61fdf9ad04b19f9ea0e1c2e69a4a90eafba9297` and `bfecba1ec480b4c9e07f656ad029de2f2aefa37d`, `docs/operations/macos-brodex-edge-2026-11-20.md` and `services/embodiment-gateway/src/furbomek_gateway/` |

## Recovery boundary

- **Mega.** Calibration EEPROM is 4,096 bytes. Its verified digest matches the
  original baseline. Preserve all bytes. The historical FF offset interpretation
  does not certify mechanical alignment.
- **Handheld.** Before and after the Nov 20 write, the purported EEPROM read
  exactly matched the first 1,024 bytes of the corresponding flash image. The
  61 differences followed application changes. The actual EEPROM is unknown.
  Quarantine all such captures, including earlier ones made by that method.
  Never use them as restoration or preservation evidence. No EEPROM write was
  reported. A successful tool exit does not establish memory identity.
- **Recovery.** Use the [wired procedure](../operations/robot-wired-maintenance.md).
  Record current MCU, signatures, private backups, full readbacks and the
  exact pages touched before any approved write. Never transplant a boot
  region, stock image, EEPROM, fuse or lock setting from the other board.
  A source revert cannot recover a device. Bootloader loss and ISP recovery
  remain unqualified.

## Supervised motion

The documented route was Hermes on Brodex through a private forwarded socket to
the Mac edge service, then USB to the ATmega328P handheld and RF to the
ATmega2560 robot. The handheld validates and re-encodes frames. Robot replies
return over that link. Computer-to-handheld USB does not tether the robot.
The ESP-01 diagnostic path handles echo and chassis supply. It does not drive
the face. Camera placement or host ownership can change between sessions.

The mixed build admitted Active, backward, two strafes and both turn directions
alongside bench-specific actions. The earlier backward attempt on the
three-cycle build failed at EXEC and ended with verified terminal STOP.
Following the Mega update, all ten supervised requests completed with DISARM
on the bare table. These were Active, low, high, middle, a forward **preset**,
backward, both strafes and both turns. The first single-phase turn results did
not resolve heading. After the host update, Active and ten two-phase turns
each verified DISARM. Three successive left turns visibly changed heading,
then three right turns brought it close to the starting orientation. No
calibrated distance, yaw, payload, endurance or unattended operation follows.

In the inspected Mac mapping, 29 names exist. The mixed Mega filter rejects
plain `sleep`, `forward`, `poke`, `defensive_brace` and `tuck_preview`.
The remaining IDs passing that filter alone are not approved actions.
Host settings determine the advertised list. IDs 8–10 already denote expressive
gestures and 11–187 are allocated to bench functions in relevant builds.
Reject incompatible pairs before arming. Neither automatic retry nor clearing
a latched STOP is an acceptable substitute for a matching command set.

The later dispatcher has requester-route STOP logic in source. The supervised
tests do not establish motor-off STOP acknowledgement across all three
ingresses. Preserve [issue 9](https://github.com/patchwerks/furbomek/issues/9)
as an unresolved qualification question. Reassess the exact current sources
before proposing an update. Do not flash the old candidate.

## Radio hold

The inspected Mega calls `setChannel(125)` and the handheld retains the
[FNHR](vendor/freenove/firmware/FNHR.zip) default in `FNHRRemote.h:82`.
The [pinned RF24 archive](https://github.com/Freenove/Freenove_Hexapod_Robot_Kit/blob/1596c5ffe07a262fa7dc6d0189de6c2321270278/ArduinoLibraries/RF24.zip)
matches the [build hash](../../firmware/freenove-guard/build.sh).
`RF24.cpp:608–611` caps the argument at 125 and writes it to RF_CH.
Under the documented [RF24 frequency mapping](https://rf24.readthedocs.io/en/latest/classRF24.html),
2400 + 125 gives a nominal **2525 MHz**. The common US bands under
[47 CFR 15.247](https://www.law.cornell.edu/cfr/text/47/15.247) and
[15.249](https://www.law.cornell.edu/cfr/text/47/15.249) end at 2483.5 MHz.

This is a source-derived concern. Actual emissions, module silicon and authorization
remain unverified. Before any transmission, including boot or telemetry that can
transmit, establish the hardware, permitted configuration and applicable local
rules. Treat RF-capable equipment as isolated until resolved. Any required radio
change must be coordinated on both ends and requalified under controlled
conditions. A successful past exchange cannot settle compliance.

## Head admission and timer limits

Both Mac bench enable and ordinary actions can run chassis ARM before an
action-specific decision. ARM enables A15/PK7 then A14/PK6 on the V3.1
[reference](vendor/freenove/INDEX.md). A future head-only path must avoid
both, including preflight. Normal DISARM, faults and emergency STOP all need
a hardware driver disable and explicit removal of PWM for the separate AA
domain. Timer4 services the watchdog even during some foreground stalls.

The [pinned Servo archive](https://github.com/Freenove/Freenove_Hexapod_Robot_Kit/blob/1596c5ffe07a262fa7dc6d0189de6c2321270278/ArduinoLibraries/Servo.zip)
also matched its build checksum. `Servo.h:89` allocates 12 servos per timer.
`avr/Servo.cpp:42,226,247–250` selects the timer from the construction index.
The [patch](../../firmware/freenove-guard/patches/ServoTimers.patch) retains
timers 5, 1 and 3. One RobotAction with six legs and three Servo members per
leg predicts 12 indices on Timer5 and six on Timer1. Timer3 remains a
**candidate**. Verify linked allocation, interrupt ownership, D2/D3 continuity,
disable and fault pins before assigning it. No live pin behavior was tested.

## Offline verification

Run `node --test docs/hardware/tests/controller-records.test.mjs` from the
repository root. The test compares each board to its newest recorded verified
write, checks the handoff boundary and rejects unsafe EEPROM recovery claims.
It reads no devices. The source, digest and history review on 2026-12-31
added no measurements, firmware or live permissions. See the
[six-stage plan](head-integration-plan.md) for the remaining work.
