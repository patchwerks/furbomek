# Furb-o-Mek visual schematics

The [movement schematics](movements/README.md) document the November bench configurations’
guarded gestures and gait phases as numbered, image-generated plates
with exact command tables and camera observations.

**Updated 2026-10-28:** [sheet 07](07-chassis-reference-measurements.md) adds the approximately 115 x 115 mm body-envelope derivation and applicable Freenove PDFs. [Sheet 08](08-head-direct-drive.md) supersedes button emulation as the preferred head path: existing Mega/RF -> onboard H-bridge -> two motor wires, with the existing four-AA box aboard the chassis. The [source index](reference/README.md) locates the vendor and patent documents and records their provenance hashes. No head hardware or firmware was installed or tested by this update.

These sheets are architecture, evidence-navigation, and planning aids. They are **not fabrication drawings, verified wiring diagrams, or proof that a proposed part fits**. Before hardware changes, measure dimensions, voltages, current, polarity, continuity, board revision, firmware, connector pinout, and failure behavior on the actual unit.

## Runtime boundary shown across the set

Normal autonomous operation is untethered from both the handheld movement remote and the yellow facial-control box. Neither is externally connected or authoritative at runtime. The final path is:

`offboard Hermes/MCP -> existing USB/RF bridge -> existing robot Mega -> onboard H-bridge -> two head-motor wires`

This is the proposed head extension of the current bench transport. The PC-side handheld is electronically used as a radio bridge, not cabled to the head or human-operated. Strong link authentication and unattended qualification remain open; finite sequence ordering is not authentication. No second MCU/radio is implied.

If a legacy head PCB is useful after characterization, it may be mounted inside the robot and driven electrically. The external buttons, knob, cable, and human control authority are removed. An independent actuator-power cutoff remains mandatory safety equipment.

## Evidence status

| Status | Meaning |
|---|---|
| Observed | Visible in repository evidence or supplied photographs |
| Measured | Recorded from this unit with method/tool/date |
| Reference / inferred | Consistent with a vendor platform or comparison source; not confirmed |
| Patent-described | Present in a cited patent embodiment; not proof of this unit |
| Proposed | Future interface or configuration; not installed |
| TBD | Requires the stated measurement or experiment |

## Sheets

| Sheet | Visual | Technical note | Scope |
|---|---|---|---|
| 01 | [PNG](./01-physical-system-blueprint.png) | [Physical system](./01-physical-system-blueprint.md) | Observed chassis/head and physical boundaries |
| 02 | [PNG](./02-onboard-control-electronics.png) | [Onboard control electronics](./02-onboard-control-electronics.md) | Controller, servo banks, WLAN/radio evidence |
| 03 | [PNG](./03-head-actuation-control-deck.png) | [Head actuation control deck](./03-head-actuation-control-deck.md) | Yellow-deck characterization and internalization |
| 04 | [PNG](./04-control-path-blueprint.png) | [Control path](./04-control-path-blueprint.md) | Untethered runtime and safety ownership |
| 05 | [SVG](./05-furby-audio-mechanism.svg) | [Furby audio and mechanism](./05-furby-audio-mechanism.md) | Patent-described 1998 architecture vs project audio proposal |
| 06 | [SVG](./06-eye-camera-integration.svg) | [Eye/camera integration](./06-eye-camera-integration.md) | Current external camera, reversible insert, long-range research |
| 07 | [SVG](./07-chassis-reference-measurements.svg) | [Chassis dimensions](./07-chassis-reference-measurements.md) | Official scaled outline, approximate body envelope and V3.1 reference |
| 08 | [SVG](./08-head-direct-drive.svg) | [Direct head drive](./08-head-direct-drive.md) | Existing Mega/RF plus onboard AA/H-bridge; proposed replacement path |

The four existing PNGs were produced from the listed user-supplied photographs with image-generation assistance. Their labels remain planning aids; their paired notes now define the claims and stop conditions. The two SVGs are repository-native, selectable-text line art authored from cited evidence.

### 1. Physical system

[Image](./01-physical-system-blueprint.png) · [Technical note](./01-physical-system-blueprint.md)

Status: chassis, head, servos, battery bay, and legacy deck are observed; exact component identities, power topology, balance, and gateway placement remain inferred, proposed, or TBD as labeled.

### 2. Onboard control electronics

[Image](./02-onboard-control-electronics.png) · [Technical note](./02-onboard-control-electronics.md)

Status: V3.1 and ESP8266EX markings are observed; Mega identity/readback and eight bounded chassis actions have evidence. The older image's unconfirmed identities/new-gateway labels are superseded. Head drive, electrical cutoff and unattended use remain unqualified.

### 3. Head actuation control deck

[Image](./03-head-actuation-control-deck.png) · [Technical note](./03-head-actuation-control-deck.md)

Status: the legacy yellow deck is observed and limited to characterization; its external controls and cable are removed from normal runtime after a measured internal interface or replacement driver is validated.

### 4. Control path

[Image](./04-control-path-blueprint.png) · [Technical note](./04-control-path-blueprint.md)

Status: legacy control paths are reference evidence only; the untethered offboard-service-to-robot-mounted-gateway path is proposed and must pass watchdog, TTL, interlock, and loss-of-link tests.

### 5. Furby audio and mechanism

[Image](./05-furby-audio-mechanism.svg) · [Technical note](./05-furby-audio-mechanism.md)

Status: the 1998 processor/speech/DAC/speaker and motor/cam/position lanes are patent-described, actual installed electronics remain TBD, and the unified project TTS/OBS/local-playback path is proposed.

### 6. Vision integration options

[Image](./06-eye-camera-integration.svg) · [Technical note](./06-eye-camera-integration.md)

Status: the external OBS camera is the current baseline; reversible head insertion and the 1–3 mile link are proposed research gated by fit, site, link, and regulatory evidence.

## Cross-sheet safety rules

- No raw servo, GPIO, PWM, motor, shell, or OBS access is exposed to Hermes.
- The offboard service is distinct from the existing robot Mega's local control/stop role.
- Robot-side TTL, watchdog, sequence checks, mutually exclusive head directions, and unconditional `STOP` survive offboard failure.
- Video loss never authorizes continued motion and is never the stop mechanism by itself.
- Speaker reuse, camera fit, long-range RF, and exact controller identities remain TBD until measured.

## Source photographs for the existing PNGs

- Sheet 01: `IMG_5171.jpeg`, `IMG_5174.jpeg`, `IMG_5175.jpeg`
- Sheet 02: `IMG_5179.jpeg`, `IMG_5180.jpeg`, `IMG_5187.jpeg`
- Sheet 03: `IMG_5527.jpeg`, `IMG_5529.jpeg`, `IMG_5543.jpeg`
- Sheet 04: `IMG_5531.jpeg`, `IMG_5533.jpeg`, `IMG_5538.jpeg`, `IMG_5174.jpeg`

The original photographs are not committed here.

## Generation provenance

The existing four PNG sheets were generated from the listed user-supplied photographs using OpenAI image generation and remain planning aids rather than verified fabrication or wiring drawings. The new sheet 05 and 06 SVGs are repository-native vector evidence/design sheets authored from the cited patent, vendor, standards, and technical sources. The original photographs are not committed, and this index contains no personal information.
