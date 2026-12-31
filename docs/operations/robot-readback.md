---
created: 2026-10-15T22:19:14Z
branch: work/61-robot-evidence
author: patchWERKS / Codex
status: active
---
# Robot USB identity and installed-image preservation

**Historical Mega procedure.** Before any new operation read the
[controller record](../hardware/controller-baseline.md) and
[wired maintenance requirements](robot-wired-maintenance.md). The handheld
uses a different bootloader. Its reported EEPROM bytes reproduced application
flash and are excluded from recovery. The October instructions below do not
establish current mappings, authorization or RF clearance.

Observed on Brodex, 2026-10-15. Read root `AGENTS.md` and
[`hardware records`](../hardware/README.md) first. This is an agent runbook, not
an instruction to make the operator repeat completed discovery.

## Completed evidence

- Original robot and remote [photos](../hardware/evidence/README.md) are committed.
- Freenove chassis/controller; ESP-01 module marked ESP8266EX.
- CH340 USB, 115200 baud. Echo `80 00 81` returns `80 01 81`.
- Wiring/STK500v2 bootloader reports MCU signature `0x1e9801` (ATmega2560).
- 262144 flash bytes and 4096 EEPROM bytes were read, then independently verified
  by AVRDUDE rereading the controller. Both operations exited zero.
- Flash contains `Freenove Hexapod Robot` at `0xb231`, `ATmega2560` at `0x3e0e4`
  and `Arduino explorer stk500V2 by MLS` at `0x3e0ef`, in the upper boot region.
- After exiting the bootloader, the application echo still returned `80 01 81`.
- No flash/EEPROM writes, chip erase, fuse/lock changes or motion commands issued.

Hashes and complete metadata are in [`firmware.json`](../hardware/firmware.json).
The hash identifies the installed image even though its source release is unknown.
Do not confuse the bootloader's reported programmer version `2.10` or embedded
`Mar  7 2013` string with the application version or installation date.

## Tool provenance and host changes

AVRDUDE was absent. Ubuntu package `7.1+dfsg-3build2` and runtime libraries were
downloaded with `apt-get download` and extracted using `dpkg-deb -x` under
`/tmp/opencode/avrdude-7.1-readonly/root`. No package was installed system-wide.
Package SHA-256 is recorded in `firmware.json`; AVRDUDE reported version 7.1.
The invocation explicitly supplied the extracted `etc/avrdude.conf` and temporary
`LD_LIBRARY_PATH`; no config or persistent device-permission change was made.

Dependencies: `libftdi1` 0.20-4ubuntu3, `libhidapi-libusb0` 0.14.0-1build1,
`libusb-0.1-4` 2:0.1.12-35build1. Existing system libraries supplied the rest.
Consult [version-matched options](https://avrdudes.github.io/avrdude/7.1/avrdude_3.html)
before reproducing a command. Temporary binaries are not a deployment dependency.

## Read-only method

**Actuator energy was physically disconnected by the operator.** Opening serial
or entering/leaving the bootloader resets the board and can run servo startup
code. Reconfirm current physical isolation before any future session. Do not
assume historical test conditions still hold. No concurrent serial owner was
found before the read. Keep one exclusive operator/process during this procedure.

The essential AVRDUDE arguments were:

```sh
# These assume the version-verified tool/config is supplied by the agent.
# Signature only: all commands use no-write and disable auto-erase.
avrdude -n -D -p m2560 -c wiring -P /dev/ttyUSB0 -b 115200 \
  -U signature:r:-:h

# Read into a NEW private directory, never overwrite the preserved baseline.
avrdude -n -D -p m2560 -c wiring -P /dev/ttyUSB0 -b 115200 \
  -U flash:r:flash.bin:r -U eeprom:r:eeprom.bin:r

# A second device read verified the saved files without modifying the MCU.
avrdude -n -D -p m2560 -c wiring -P /dev/ttyUSB0 -b 115200 \
  -U flash:v:flash.bin:r -U eeprom:v:eeprom.bin:r
```

The actual commands used `timeout --signal=TERM 120s`, the extracted absolute
binary/config/library paths and absolute private output paths. The readback used
`sudo -n -u lock -g dialout` for scoped device access; group membership was not
changed. The signature probe used `sudo -n`. `-D` implies `-A`, retaining trailing
erased bytes so the raw flash file spans the full expected address space.
Never add `-e`, `-F`, `:w:`, oscillator calibration, or interactive terminal mode
to this preservation procedure.

## Private artifacts and rollback

On Brodex the preserved baseline is:

```text
~/.local/state/furbomek/firmware-backups/2026-10-15/
  flash.bin       262144 bytes
  eeprom.bin        4096 bytes
  readback.log
  verify.log
```

Directory mode is 0700; files are 0600. These runtime/device artifacts are not
source/configuration and must not be added to Git or Chezmoi. Copy them to
approved private backup storage before any later destructive firmware operation.
Do not publish unknown binary dumps or calibration data. The photos, in contrast,
were explicitly authorized by the operator for repository storage.

No device-memory change was made, so no restoration was needed. **Restoration has
not been tested.** A serial bootloader may not expose protected bytes and can
synthesize signature/fuse/lock responses. Fuse/lock state is not captured. Full
file size and upper boot strings are useful readback evidence, not a guarantee
that a bootloader-erasing failure is recoverable over USB. Preserve ISP recovery
options before any bootloader/fuse change. No such change is currently authorized.

## Next safe programming step

Do not ask for the same photographs again. Use the preserved evidence and the
[downloaded official references](../hardware/vendor/freenove/INDEX.md). The V2.0
and V3.2 schematics differ in servo supply-group wiring; do not choose a power
pin map based on MCU identity alone.

The [project safety diagnostic](../../firmware/robot-safety/README.md) is now
implemented, natively tested and reproducibly cross-compiled. It provides bounded
STOP/lease/CRC/framing behavior and atomic fault/command ordering, but contains no
actuator adapter, no gait or authenticated boot freshness, and does not configure
the hardware watchdog. Inherited bootloader watchdog state remains unqualified.
It is not a replacement operational image or a simulated robot.

Before any write, qualify installed output/power mapping, present physical
isolation and the restoration/ISP recovery limits. Before powered motion, add and
test the measured adapter, local hardware watchdog/reset behavior, inactive boot
outputs, head interlocks, supported chassis and independent cutoff. Preserve the
baseline. These hardware gates, not a missing stock version label, block flashing
and Hermes motion. No firmware was flashed during diagnostic development.

## Bench observation, 2026-10-16

The operator reports USB unplugged, batteries installed and the robot raised off
the desk. Live `lsusb` confirms no CH340 bridge is connected; only the Kinect is
available for this inspection. No robot serial device was opened or command sent.

No camera-capture owner was running. A one-shot, ordinary-user capture held the
existing `/data/furbomek-media/host-session.lock`, used the current X11 display and
Xauthority, and ran the already-built capture binary with `--seconds 4` into a new
owner-only shared-memory directory. OBS and the renderer were not launched.
It produced 109 frames, approximately 27.186 paired FPS, and matching registered
and 1920x1080 optical JPEGs. The optical frame visibly shows the robot raised on
an oval white case. It does not show all foot clearances, support restraint,
battery cutoff or power-switch/head-power state. A side/underside camera view is
the next physical prerequisite, not another controller-identification photo.

Private images, metadata and capture log are preserved at
`/data/furbomek-media/bench-2026-10-16-1146`; the optical image hash is recorded in
`hardware.json`. Do not commit these private camera frames. Capture logged
`capture_complete frames=109` followed by a core-dump report during teardown;
no capture process remained afterward. The acquired frames are fresh evidence,
but this is not proof of reliable continuous camera supervision. Do not silently
turn this observation into a claim that powered testing or cutoff acceptance passed.

### Second camera and power-control terminology

A newly connected Logitech C930e (`046d:0843`) successfully supplied a fresh
1280x720 side image through `/dev/video0` using a bounded FFmpeg V4L2 capture.
No Kinect owner or robot USB device was running/connected. The private image is
`/data/furbomek-media/bench-2026-10-16-camera2/c930e-side.jpg`; its hash is in
`hardware.json`. It shows the side of the robot on the broad padded case, but
does not expose the board's switch, battery contacts or full leg movement envelope.

The official V3 tutorial, page 16, depicts the blue square actuator on a white
pushbutton housing marked **POWER**. This is the hardware power control, identified
as S1 in the official schematics, not the small RESET button. Its position/state
has not been verified on the installed board from the current live views.

Earlier wording about a “battery power disconnector” was imprecise: no separate
disconnect connector has been identified on this modified robot. Do not direct
the operator to unplug the visible white connector as if it were known battery
wiring. For handling, removal of both cells and USB isolates the stock controller
from those sources; that is not evidence of an accessible, tested emergency
cutoff during motion. Identify the actual POWER control and its accessibility
before claiming cutoff acceptance.

### Exposed control, V3.1 marking and reported leg fault

The operator subsequently slid the clear plate aside and supplied three more
[original photos](../hardware/evidence/2026-10-16/manifest.json). The POWER control
is now directly visible and accessible; the adjacent board marking reads V3.1.
This supersedes the earlier hidden-switch/unreadable-revision observation, but
does not prove its electrical OFF state or cutoff behavior.

The operator reports stock power-up expands the other legs, while the rear-right
leg stops short; the photographed asymmetry is preserved. The operator then moved
the leg manually. Cause is unverified: do not label a motor, cable, gear, horn or
calibration as failed from this photo alone. Freenove's archived troubleshooting
guide, page 1, warns to turn power off immediately if a servo is stuck, to avoid
servo/controller damage. Do not force powered joints or repeatedly cycle startup
against suspected binding.

At this inspection `lsusb` still showed both cameras and no CH340 robot bridge;
neither `/dev/ttyUSB*` nor `/dev/ttyACM*` existed. No serial command or movement
check was performed. Keep batteries installed if desired, but use motor power OFF
before reconnecting controller USB for non-actuating communication checks.

The pinned reference source has a per-leg foot-displacement request:
`FNHROrders.h::requestMoveLeg` (30), with leg index 1–6 and relative XYZ parameters.
`FNHRComm.cpp` dispatches it to `LegMoveToRelativelyDirectly`, which uses the
controller's software-estimated leg points and returns an acknowledgement, not
measured servo-position feedback. It is not a raw single-servo jog or a guarantee
that manually displaced hardware will move only a small distance. The physical
rear-right-to-firmware-index mapping remains unverified. Do not automatically
enter installation/calibration states, write offsets, or flash a vendor test
sketch to make an individual-leg check appear to work. Hardware stop/clearance and
fault isolation remain separate from protocol availability.

## Changelog

- 2026-12-31 · [#61](https://github.com/patchwerks/furbomek/issues/61) · Separated the Mega readback procedure from invalid handheld EEPROM results.
