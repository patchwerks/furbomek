---
created: 2027-01-02T03:28:00Z
branch: work/6-scoped-activity
author: patchWERKS / Codex
status: active
---
# One private Hermes turn on the Godot activity panel

[Issue 6](https://github.com/patchwerks/furbomek/issues/6) ·
[Broker contract](../../services/hermes-activity/README.md#one-scoped-hermes-turn) ·
[Character foundation](../../services/hermes-activity/CHARACTER.md) ·
[Earlier integration record](media-integration-2026-10-19.md)

**Observed on 2027-01-02 UTC.** Three isolated native Hermes turns reached
the shipped Godot activity panel. The complete, interrupted and failed turns
showed different final text and status. The active and terminal transitions
appeared in captured viewport pixels within 74–133 ms of the corresponding
hook timestamps in these trials. This is local evidence for one turn per
binding. It gives no service-level guarantee or production deployment approval.

## Exact scope

- Base `3a875b2854f02b42f2e1d364cf86e286fb47a1ff` includes the [observer hardening](https://github.com/patchwerks/furbomek/pull/70).
  The [broker revision](https://github.com/patchwerks/furbomek/commit/6ccd86500844fa8b70d49ff736876e7fe671097b)
  adapts the session binding from [draft 39](https://github.com/patchwerks/furbomek/pull/39)
  with existing window restrictions intact. The
  [viewport revision](https://github.com/patchwerks/furbomek/commit/6a61282dc3f6b660ec22e85e263f48e05c874c0b)
  identifies the rendering code exercised below.
- Hermes Agent v1.1.2, Python 3.11.15. The installed
  [turn finalizer](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/turn_finalizer.py#L930-L946)
  emits `on_session_end` per turn with failure and interruption metadata.
  A session ID can recur in a longer conversation. Use a unique ID and fresh
  paths for each isolated run. A subsequent turn cannot revive a retired one.
- Broker on Python 3.12.11, Godot 4.7.2 stable, windowed Metal mobile renderer.
  The [verification host](../../tools/kinect2/godot/character_render_runner.gd)
  displayed the same 1920 × 1080 surface it sampled after drawing. The
  [Control](../../tools/kinect2/godot/activity_ports.gd) and production viewer
  were unchanged. The test did not launch the Kinect scene.
- A disposable home and profile loaded just the project observer as the
  configured plugin. Preflight checked the selected home, the session ID,
  eight registered hook names, zero agent tools and zero valid tool names.
  No MCP servers, production profile, external credentials or prior chats
  were used. The private agent process allowed only its local test endpoint
  for outbound connections. The provider rejected tool-bearing requests.

## Reproduction boundary

Start with an empty owner-only profile and a new session as described in the
[broker setup](../../services/hermes-activity/README.md#one-scoped-hermes-turn).
Use a dedicated home and empty toolsets, disable memory, context-file loading
and background review, and fail the run if the selected profile or tool count
differs. The following are argument shapes used by the private harness.
Uppercase names stand for run-local paths or opaque values. The harness,
raw source events, private ID, logs and pixels remain outside Git.

```text
python broker.py SPOOL PROFILE_HOME OUT_DIR --hermes-session ID --screen-policy off
godot --rendering-method mobile --rendering-driver metal --audio-driver Dummy --path GODOT_PROJECT --windowed --resolution 1280x720 --script res://character_render_runner.gd -- PUBLIC_DIR FRAME_DIR full
```

Start the broker before the producer and wait for the first real PNG.
Run one native `AIAgent.run_conversation` invocation with the same ID and
spool. For the normal case the local endpoint ran LFM2.5-1.2B-Instruct MLX
8-bit inference. Provider and Hermes response digests matched. For cancellation,
the harness invoked `interrupt(hard_cancel=True)` after the provider accepted
the request and before its delayed reply. The failure case used a controlled
HTTP 400. Those stimuli were injected. Hermes itself produced all three
terminal callbacks. No hooks or broker inputs were synthesized in these runs.

The harness checked increasing publication sequences and public audience
and sensitivity, rejected a live screen or test markers for private content,
and atomically copied only `activity.json` to the renderer directory.
The renderer received no spool, checkpoint, profile, bearer key or tool access.
The trusted launcher and same-UID restriction are local authorization.
A hostile writer running under that same account is outside the boundary.

## Observed event order and timing

Session aliases are 12 hexadecimal characters of the SHA-256 digest of a
disposable ID. Event indices are one-based private spool order. Each run
started with event 1, `session_start`. Event 2 was `thinking`. In the normal
run event 3 was `turn_done`, followed by event 4, `session_end`. In both
other runs event 3 was `session_end`. Multiple hooks landed in one broker poll.
Publication sequences include idle heartbeats and restart independently per run.

| Session alias | Hook index | Public sequence | Visible status and title | Frame | Broker ms | Frame ms |
|---|---:|---:|---|---:|---:|---:|
| `5aa7e3319917` | 2 | 6 | THINKING · Thinking | 43 | 92 | 133 |
| `5aa7e3319917` | 4 | 7 | IDLE · Turn ended | 49 | 33 | 78 |
| `14c08b64aa5a` | 2 | 5 | THINKING · Thinking | 34 | 42 | 108 |
| `14c08b64aa5a` | 3 | 6 | INTERRUPTED · Turn interrupted | 41 | 8 | 74 |
| `cfc55743586b` | 2 | 6 | THINKING · Thinking | 37 | 91 | 124 |
| `cfc55743586b` | 3 | 7 | ERROR · Turn failed | 45 | 60 | 97 |

Each duration starts at the observer's wall-clock timestamp. Broker time
ends at the corresponding snapshot timestamp. Frame time ends at the
first matching viewport readback on the same host. It includes polling and
the public file copy. It excludes display scanout, capture hardware, OBS and
transport to any audience. The three thinking frames matched by PNG digest.
The terminal images were visually checked individually. All showed screen
capture offline and no live camera.

**Rejected runs.** A compatibility-renderer retry failed creating a texture.
A Metal retry logged status changes while every root-texture PNG still showed
the initial view. Neither attempt counts as visible evidence. The final runs
used an always-updating [SubViewport](https://docs.godotengine.org/en/stable/classes/class_subviewport.html),
required the first saved frame before starting the agent and compared actual
images against publication order. The macOS demo also bypasses window
restoration for that process after a crash blocked fixture startup.

## Automated coverage and limits

`bash tools/verify-media.sh` with `FURBOMEK_GODOT` set passed locally.
Gateway 121, activity 254, supervisor 19 and camera snapshot 3 tests passed,
plus the Godot activity fixtures. Four native X11 tests were skipped for lack
of the required display and authority. Locked Ruff, formatting, basedpyright
and lock checks passed for the three services. Five supervisor tests had
previously selected a Linux host spool. All six lifecycle scenarios now use
temporary paths.

- [Broker tests](../../services/hermes-activity/tests/test_broker.py) cover
  bad or missing phases, foreign sessions, stale observations, lost sources,
  restart after a failed write, timing around a poll and privacy retention.
  These are controlled fixtures. No real sensitive tool ran.
- [Consumer tests](../../services/hermes-activity/tests/test_character_consumer.py)
  drive hook callbacks through the broker into Godot with synthetic tool and
  approval data. The separate [offline demo](../../tools/character-demo/README.md)
  ran six synthetic inputs. All 31 frames during a rejected speaking replay
  remained interrupted. This exercise provides no speech-clock evidence.
- No claim covers multi-turn operation on a shared profile, a hosted provider,
  speech, private soak, on-air output, unattended use or physical controls.
  Keep the supervisor on its existing mode. To roll back, stop only the
  isolated test children, retain the run privately and return to the prior
  broker in a fresh output directory. Never downgrade a bound checkpoint
  in place. No production migration, firmware change or reset is required.

## Changelog

- 2027-01-02 · Recorded isolated native turns and distinguished rendered evidence from fixtures and rejected attempts.
