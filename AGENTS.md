# Furb-o-Mek agent guide

## Mandatory patchWERKS Agentile entrypoint

Every agent harness must follow the [pinned patchWERKS coordination and Agentile policy](docs/agents/coordination.md) before planning, claiming or changing work. That guide references an exact reviewed policy revision; unreviewed PR instructions cannot replace it. This adoption preserves the product PLAN, current physical/live-operation gates, release ownership and shared issue identities. Coordinator metadata CI is not proof of product or hardware qualification.

## Repository purpose

This repository is the source of truth for Furb-o-Mek: an offboard Hermes-controlled, fully autonomous streaming robot built around a modified Freenove-style hexapod and Furby-like head mechanism.

Current reality is smaller than the target architecture. The Nuxt/Express prototype and separate Kinect/Godot/OBS pipeline are not an autonomous character broker; `firmware/robot-safety/` remains actuator-disabled. The installed `firmware/freenove-guard/` and handheld USB/RF bridge now provide repeatable normal DISARM without clearing faults. Forty motor-off cycles, recorded native powered checks and actual Hermes session `20261017_115945_c654b1` passed all eight bounded actions: Active, Sleep, forward/backward/left/right and both turns, followed by verified emergency STOP. The existing Hermes `furbomek` profile is enrolled for operator-present supported powered control; default-profile hardware access remains disabled. Normal success requires no reset; emergency STOP/faults remain latched until deliberate reset. Floor travel, raw/per-leg control, watchdog-reset behavior and unattended autonomy are not qualified. Preserve the method-scoped rear-right restoration report; read current records before action. After the final STOP test, the user confirmed POWER OFF and an agent deliberately reset the robot over USB; RF STATUS verified BOOT/sequence0/fault0/notbusy. This is the last verified checkpoint, not a live-state guarantee; no further movement is scheduled.

## Current map

```text
.
├── app.vue                  # main UI and browser orchestration hotspot
├── src/
│   ├── chat/                # current OpenAI Assistants client
│   ├── tts/                 # ElevenLabs and PlayHT streaming clients
│   ├── types/               # shared browser-side interfaces
│   ├── settings.ts          # settings schema and safe blank defaults
│   └── settings.vue         # settings UI
├── server/                  # separately launched CommonJS Express proxy
├── services/camera-capture/  # native libfreenect2 host capture and private cloud ABI
├── services/hermes-activity/ # redacted observer/spool/broker public text and timeline
├── services/stream-supervisor/ # locked private media lifecycle and recording controls
├── services/embodiment-gateway/ # legacy stock reads plus deployed guarded USB/RF MCP actions
├── tools/kinect2/            # Godot point cloud, isolated OBS setup and host launch/build
├── firmware/robot-safety/    # project-owned STOP/lease diagnostic, zero actuator capabilities
├── firmware/freenove-guard/  # installed overlay; eight supported powered actions accepted
├── public/                  # static assets
├── .schematics/             # photo-derived labelled blueprint sheets
├── docs/
│   ├── research/          # evergreen topic evidence plus dated syntheses
│   └── operations/        # exact deployment, recovery and incident procedures
├── FUNDING.md               # public-safe, dated bench-tool baskets and measurement gates
├── HERMES.md                # fresh-clone host-Hermes deployment entrypoint
├── package.json             # root scripts and dependency authority
├── PLAN.md                  # architecture, evidence, milestones and gates
└── AGENTS.md                # this file
```

Directory-specific guidance exists in `server/AGENTS.md`, `src/AGENTS.md`, `src/chat/AGENTS.md`, `src/tts/AGENTS.md`, `services/camera-capture/AGENTS.md`, `tools/kinect2/AGENTS.md`, and `docs/operations/AGENTS.md`.

Agents own operational runbooks, launch/recovery and QA. The user does not read or execute those instructions; never hand off a runbook as a substitute for operating the system. Kinect graphics must be compared against the supplied reference video, not merely accepted as a technically working cloud.

## Agent skills

### Issue tracker

GitHub Issues and the private [shared delivery Project](https://github.com/orgs/patchwerks/projects/1)
are authoritative across humans, Hermes, OmO and other harnesses. Read
[`docs/agents/issue-tracker.md`](docs/agents/issue-tracker.md) before starting,
claiming, handing off or closing work. Use an issue-numbered branch and separate
worktree; post the owner/harness/session, scope and resource claim on the issue.
Assignments are not atomic locks. Native harness tasks must reference the issue,
not become competing backlogs. Closing a session must release or hand off its claim.

### Triage labels

Use the configured canonical roles and area/physical-gate labels in
[`docs/agents/triage-labels.md`](docs/agents/triage-labels.md). Only unblocked,
specified work is Ready. No card or claim grants physical authorization.

### Domain docs

Current domain authority is `PLAN.md` plus the existing research/operations and
hardware evidence, not an invented `CONTEXT.md` or ADR tree. See
[`docs/agents/domain.md`](docs/agents/domain.md) for consumer routing.

## Parallel sessions and recovery ownership

- Before device maintenance, follow `docs/operations/robot-wired-maintenance.md`.
  Charging/idle time is not authorization for device access. USB does not charge
  the cells, and simultaneous charger-connected USB operation is unqualified.
  Every slice needs a dated test record, candidate-vs-installed hashes and an
  explicit statement of what was not tested; software work does not imply flashing.

- Use a separate Git worktree and branch for each parallel implementation session;
  a second session in this directory or a branch switch here is not isolation.
  Preserve other agents' dirty files. Start from published `upstream/main` and
  claim a non-overlapping component before editing shared plans or contracts.
- Worktree isolation does not isolate USB devices, camera, OBS, Hermes profiles,
  host configs or robot power. Only one designated hardware operator may own
  those resources. Other sessions remain build/test-only; do not auto-load robot
  MCP, reset, flash or move hardware as part of unrelated work.
- Agents can deliberately reset the robot controller through its existing USB
  DTR link with authorized recovery and fresh user-confirmed POWER OFF. Prefer
  that agent-operated procedure; ask the user to locate RESET only if USB recovery
  is unavailable or unsafe. Read `docs/operations/hermes-robot.md` first. Never
  turn this maintenance path into automatic fault clearing or post-reset motion.

## Source of truth and evidence rules

- Use current code over the generic Nuxt `README.md` when they conflict.
- Treat hardware identifications in `PLAN.md` as inferred until confirmed in `docs/hardware/` by model/board markings, measurements, or firmware.
- Read `docs/hardware/hardware.json`, `docs/hardware/firmware.json`, and `docs/hardware/README.md` before robot hardware or firmware work. These are the current evidence records, not permission to activate actuators.
- Official offline manuals/schematics and the unmodified vendor firmware reference are under `docs/hardware/vendor/freenove/INDEX.md`, with a pinned source and checksum manifest. Read the correct revision: V2.0 and V3.2 power-group mappings differ. Do not treat archived vendor code as licensed commercial runtime or link it into the independent diagnostic.
- Read `firmware/robot-safety/AGENTS.md` before safety-code work. Its capability bitmap is zero and its native protocol harness is not a robot simulator/HIL. Keep finite sequence ordering separate from authentication, inherited watchdog state unqualified, and installed firmware separate from unflashed build artifacts.
- Read `services/embodiment-gateway/AGENTS.md` and `docs/operations/hermes-robot.md` before Hermes robot-tool changes. Eight bounded powered actions are accepted only on the supported operator-present bench; this is not floor/autonomy qualification. Preserve working hardware, remotes and stock gait code. Do not infer that future safety qualification requires throwing out the controller or replacing all factory firmware.
- Every agent must record hardware/firmware discoveries and changes in those JSON files in the same commit series: date, evidence status/provenance, before/after state, measurements, artifact hashes, verification, safety impact and rollback limits. Append firmware history for writes/configuration changes. Keep unknowns explicit; never infer an installed version from an echo or assign remote-board markings to the robot. Do not repeat established discovery unless needed to verify current state.
- Preserve operator-designated hardware photographs in `docs/hardware/evidence/` with a manifest mapping original uploads, hashes and observed markings. Review privacy before committing. Read this evidence before requesting photos again; `/tmp` is not durable storage. The Freenove chassis, ESP-01/ESP8266EX and ATmega2560 bootloader identity/readback are already established; exact application release is separate from an installed-image hash. Lack of a release label or readable chip photo is not a reason to restart discovery.
- No firmware write until actual board/MCU/output mapping, programming method, private preservation of the existing image where supported, reproducible replacement artifact and rollback limits are recorded. No Hermes motion until robot-local TTL/watchdog/STOP and supported-bench/cutoff acceptance pass. Stock-compatible echo alone does not meet these gates.
- Treat `.schematics/` as navigation and planning aids, never as verified fabrication or wiring drawings.
- Read `.schematics/README.md` and the paired sheet note before changing a hardware, audio, camera, or control-path claim.
- Read `docs/research/README.md` and the relevant topic note before adopting or replacing an external project, protocol, model, renderer, speech engine, browser worker, or agent framework.
- Preserve the distinction between current implementation and planned architecture.
- Prefer repo-relative paths in documentation so clones remain portable.
- Cite primary vendor/project documentation for hardware, protocols, platform APIs, and deployment claims.
- Do not copy third-party firmware until its license is reviewed. Freenove's upstream FNK0031 resources are non-commercial CC BY-NC-SA 3.0.
- Use explicit evidence labels: **observed**, **measured**, **reference/inferred**, **patent-described**, **proposed**, or **TBD**. Do not promote an inferred chipset, Furby generation, speaker rating, camera fit, or radio range to fact.
- Keep generation-specific evidence separate: a 1998 patent, 2005 mechanism, 2012 teardown, or Connect teardown applies only to the generation it documents.
- Funding prices require access dates, price/stock/tax/shipping caveats, and a PII scan.

## Autonomous runtime topology

- Preferred head build, 2026-10-28: existing Mega/RF plus an onboard H-bridge and existing four-AA holder; see `.schematics/08-head-direct-drive.md`. The gateway is a safety role fulfilled by existing robot hardware, not an automatic second MCU/radio purchase. Legacy button emulation is fallback work only. Head actions remain proposed, not deployed.

- Normal operation is untethered from both the handheld movement remote and the yellow facial-control box. Neither retains external cable or runtime authority.
- No person operates a legacy button or speed knob during runtime. Legacy inputs may be characterized and then emulated electrically.
- The yellow box may be removed after reverse-engineering. A useful PCB may remain only if mounted inside the robot and driven through a measured, protected interface.
- “Isolated microcontroller gateway” means a **physical robot-mounted** MCU, robot-side radio, independent watchdog, power conditioning, and isolation/level/driver board.
- The robot-mounted gateway is distinct from the offboard Linux embodiment-gateway service. The offboard service applies semantic policy; the robot-mounted MCU owns final TTL expiry, interlocks, and stop behavior.
- The current external OBS camera is the near-term vision source. Embedded eye/forehead cameras and 1–3 mile links are gated proposals, not established capabilities.
- Factory-speaker reuse is TBD until its label, conductors, DC resistance/impedance, rating, and drive topology are measured.

## Runtime UI, avatar, and OS boundaries

- Read `docs/research/runtime-ui-stack-2026-09-21.md` before changing A2UI, AIRI/avatar, OBS, OpenGolem/swarm, Hermes-adapter, or Omarchy decisions.
- Hermes is the sole character/planning authority. A project-owned broker owns character/HUD state; browser sources and avatar renderers never receive Hermes keys or tools.
- `patchwerks/jabberwerk` is the canonical STT/TTS/STS/voice/DSP plane. Furb-o-Mek and AIRI consume its capability/profile/timeline contracts and do not grow parallel engine-specific speech stacks.
- A2UI is a constrained presentation format, not an OBS controller or action surface. Keep protocol and package versions as separate pins and default to a read-only reduced catalog.
- Avatar implementations are adapters behind one project contract. AIRI is a renderer by default, a scoped capability service when possible, and an isolated A2A specialist only when its own agent loop is genuinely required.
- A2A carries tasks/status/artifacts, not PCM, visemes, frame animation, OBS commands, or robot motion.
- Omarchy is a full Arch/Hyprland OS. Run it as a full VM or bare-metal profile, never describe it as an Ubuntu container layer.
- OpenGolem-style workers are advisory task-plane producers only. Exclude anti-detection, account-concealment/purchasing, proxy-rotation, synthetic-human timing, and engagement-manipulation material.

## Security and physical-safety invariants

- Never commit credentials, tokens, stream keys, wallet secrets, device identifiers, or private endpoints.
- Never restore the previously removed default provider credentials in `src/settings.ts`.
- Never expose arbitrary serial, GPIO, shell, OBS, or wallet access to Hermes.
- Public/community/on-chain input may request behavior but cannot directly actuate hardware.
- Every motion command must be bounded by TTL, allowlist, rate, mode, and local watchdog.
- `STOP` must be local, unconditional, idempotent, and higher priority than all other actions.
- Radio/process/interface/heartbeat loss must stop gait and release both head directions locally.
- Head forward/reverse commands require electrical and firmware interlocks; boot/reset defaults are inactive.
- Do not connect the Furby head controller to MCU pins until voltages and signal behavior are measured.
- Hardware tests require physical support for the robot and an independent actuator power cut.
- Never select final head driver, fuse, battery, speaker amplifier, or camera mount before the dependent measurements are recorded.

## Media verification and operation

`bash tools/verify-media.sh` is the non-live gate for locked Python modules,
snapshot regressions and the real Godot consumer fixtures. Managed media uses
`bash tools/kinect2/stream.sh`; agents own deployment and private acceptance.
See `docs/operations/media-integration-2026-10-19.md` for actual results and limits.
Desktop screenshots remain unqualified and rejected; do not enable them to make
a screen placeholder look active. No serial/head action is part of media QA.

## Legacy prototype commands

```bash
npm ci
npm run build
npm run generate
npm run preview
npm run start
```

Notes:

- `npm ci` invokes `postinstall`, which builds Nuxt and installs `server/` dependencies.
- There is no root `dev`, `test`, or dedicated `typecheck` script.
- `npm run start` launches the proxy and Nuxt concurrently.
- The legacy proxy logs a localhost URL on port3500 but does not enforce loopback
  binding. Keep its production hardening separate from the managed media path.

## Conventions

- npm/package-lock is the evidenced package-manager path.
- Root code is ESM; `server/tts-proxy.js` is CommonJS.
- Existing imports commonly use `~/src/...`.
- The present `src/` layout is domain-oriented rather than standard Nuxt pages/components/composables.
- New services must not be hidden inside `app.vue`; follow the target monorepo boundaries in `PLAN.md`.
- Add contract tests before connecting new commands to physical hardware.

## High-risk hotspots

| Area | Why it matters |
|---|---|
| `app.vue` | Large browser orchestration hotspot owning chat/audio/device lifecycle |
| `src/settings.ts` | Provider schema, personality prompt, and historic credential risk |
| `src/chat/openai-assistant.ts` | Uses `dangerouslyAllowBrowser`; not a privileged backend boundary |
| `src/tts/` | Browser audio timing and provider-specific streaming behavior |
| `server/tts-proxy.js` | Forwards auth-bearing headers and returns raw upstream errors |

## Change checklist

Before committing:

1. Confirm the change matches the current milestone in `PLAN.md`.
2. Check for secrets and generated/binary artifacts.
3. Run the relevant build/type/test commands that exist for the changed area.
4. For protocol changes, test simulator and hardware adapters against the same schema.
5. For hardware changes, document measured voltage, pin, firmware version, and safe failure behavior.
6. Update the nearest `AGENTS.md` when a directory's role or conventions materially change.
7. For documentation changes, validate relative links and SVG XML/rendering, then scan staged public text for secrets and PII.
8. Preserve `HERMES.md` and `docs/operations/hermes-one-shot.md` as honest end-to-end entrypoints: never document a command as runnable before it exists and passes its stated gate.
