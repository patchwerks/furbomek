# Hermes public activity module

This module projects real Hermes lifecycle/tool events into bounded public text
and timeline data for the Godot consumer. Hermes remains the only planner. It
does not expose model tools, raw results, credentials, robot or OBS authority.

## Locked runtime

From this directory:

```sh
uv sync --frozen
uv run --frozen python broker.py SPOOL PROFILE_HOME OUT_DIR
uv run --frozen python broker.py SPOOL PROFILE_HOME OUT_DIR --once
```

The approved `app-window` path captures only an explicitly shared normal X11
window through its named XComposite pixmap. Build its private helper into the
operator profile, then use the independent operator control surface:

```sh
bash native/build-x11-window-capture.sh PROFILE_HOME/app-window/x11-window-capture
uv run --frozen python window_share.py PROFILE_HOME OUT_DIR list
uv run --frozen python broker.py SPOOL PROFILE_HOME OUT_DIR --screen-policy app-window --window-id 4194308
```

Keep that broker running. From a second terminal, after validating the listed target:

```sh
uv run --frozen python window_share.py PROFILE_HOME OUT_DIR share --window-id 4194308
uv run --frozen python window_share.py PROFILE_HOME OUT_DIR shutter
uv run --frozen python window_share.py PROFILE_HOME OUT_DIR resume --window-id 4194308
uv run --frozen python window_share.py PROFILE_HOME OUT_DIR status
```

`share` and `resume` bind owner-only consent to the XID, `_NET_WM_PID`, process
creation time, current UID, validated profile display generation, and bounded
window identity. Broker restart creates a new boot nonce and shutters old
consent; an operator must explicitly resume. Shutter removes both frame slots
and clears public metadata under the same lock used for capture/publication. A close, unmap, resize, stale
identity, or target switch clears pixels and requires a new explicit action.
The native producer captures the named window backing pixmap, not the root
desktop, so an occluding sibling is excluded. Alpha is composited over a fixed
color. Same-UID X11 clients remain outside this boundary's threat model.

The uppercase paths are operator-selected arguments. The normal spool is
`/dev/shm/furbomek-hermes-UID/events.jsonl`; output is the media session's private
Kinect directory. The supervisor supplies both explicitly. Cursor/privacy state
and publication sequence are checkpointed with the output. Complete records are
consumed once; partial lines, rotation, truncation and missing history are handled
without relabelling old events as new activity.

`activity.json` uses `furbomek.character.v1`, UTC ISO8601 millisecond timestamps,
increasing publication sequences and bounded TTL. It is a reduced public
projection, not an implementation of the complete future character/A2UI bus.

An explicit `--character-session OPAQUE_ID` enables a bounded local-authorized
character input on the same spool and broker. It is off by default and is not
enabled by the media supervisor. Read [CHARACTER.md](CHARACTER.md) for its strict
input, private-file authorization, cancellation/checkpoint semantics and offline
qualification limits. It does not establish real Hermes or speech integration.

## One scoped Hermes turn

For [issue 6](https://github.com/patchwerks/furbomek/issues/6), the existing
broker also accepts `--hermes-session OPAQUE_ID --screen-policy off`. This
selects the observer path directly. No character rows, renderer credentials,
new model tools, listener or additional broker are needed. Neither the CLI
nor the Python entry point allows combining it with `--character-session` or
window capture. The supervisor leaves this option off.

1. Use one dedicated profile, a new opaque ID (1–64 ASCII letters, digits,
   underscores, periods or hyphens, starting with a letter or digit) and a
   fresh owner-only output directory per turn. Create an empty, private
   regular spool before launching. Use canonical absolute paths, directory
   mode 0700 and file mode 0600. The spool and its immediate parent must
   belong to the current UID. Keep its path distinct from output files.
2. Point that profile's `FURBOMEK_ACTIVITY_SPOOL` at the same file. Start
   the broker before the producer. The [qualification record](../../docs/operations/hermes-activity-2027-01-02.md)
   documents the exercised invocation. The profile argument alone cannot
   prove which process wrote a row. Owner-only local files and a trusted
   launcher select the writer. Another process with that UID is trusted.
3. Give the renderer only `activity.json`. Keep the checkpoint, binding,
   source rows and logs private. Session and call IDs are never public.
   The public output uses fixed labels for tool categories and outcomes.
   A snapshot can combine multiple events from one poll.

A fresh matching start admits work. The first matching end retires this
binding permanently, even if delayed. A clean end shows `IDLE`, cancellation
`INTERRUPTED` and failure `ERROR`. Missing end evidence never implies success.
Tool rows are matched by their private call ID, so overlapping calls with the
same public label stay distinct. A completion shows `IDLE` only when no other
call is running. Up to 64 active calls are kept in the private checkpoint,
independently of the six public timeline rows, and expire after the same 90 s.
Exceeding that limit makes the binding unavailable. A pending approval stays
`AWAITING APPROVAL` until it is resolved. Approval hooks record the Hermes `session_id`, falling back to
`session_key` only when `session_id` is absent.
Current work and running rows expire on their own producer clocks at 90 s.
An expired active state shows `UNKNOWN`. New timely observations can resume
an unended turn. Heartbeats cannot extend a running claim past its deadline.
The snapshot TTL is at most five seconds. No timeout releases privacy holds.

Spool loss, malformed complete input, discontinuity or a backwards clock
can invalidate the binding. Restart with the same flag, source identity,
private binding marker and complete version 3 checkpoint, or start a fresh
run in new directories. A failed binding stays unavailable across restart.
Do not clear its evidence to replay a session. Unbound and character modes
continue writing version 2 checkpoints in their own output directories.

## Privacy and observer contract

The standard-library-only plugin is under `plugin/furbomek_stream/`. Install only
that package into the intended Hermes profile through the host's managed plugin
path. The hooks return `None`, do not start a desktop, do not approve/rewrite tools,
and use nonblocking writer locking. Unavailable observation is not permission to
invent activity or modify agent behavior. Hermes may itself fail closed on a
faulting policy-hook callback; this plugin does not request that authority.

Projection does not publish typed text, literal alphanumeric keypresses, command
contents, file contents, raw tool results or private URL details. Source event
logs and all media remain local/owner-only and outside Git.

**Full-desktop screenshots are not qualified.** `--screen-policy off` remains the
default and `--screen-policy bot-desktop` deliberately exits2 before capture.
`--screen-policy app-window` is a separate, explicit operator-consent capability;
observer hooks neither grant nor revoke it. Consent authorizes the selected
window hierarchy, including whatever it displays, and does not claim semantic
secret detection. Screen helpers and legacy Pillow fixtures remain non-live
full-display candidate surfaces; do not bypass the `bot-desktop` refusal.

## Verification

```sh
uv run --frozen pytest -q
uv run --frozen ruff check .
uv run --frozen ruff format --check .
uv run --frozen basedpyright
uv lock --check
```

`bash tools/verify-media.sh` from repository root also runs the actual Godot
consumer fixtures and the locked supervisor checks. Real Hermes/OBS text/timeline
acceptance is recorded in `docs/operations/media-integration-2026-10-19.md`;
window-only qualification and review remediation are recorded in
`docs/operations/window-preview-2026-11-09.md`.

### Pillow compatibility, 2026-10-30

The dependency is updated from 12.3.0 to 13.0.0 for [issue #13](https://github.com/patchwerks/furbomek/issues/13).
Upstream identifies 13.0.0 as the fix for the
[JPEG thumbnail decoder overflow](https://github.com/python-pillow/Pillow/security/advisories/GHSA-8g5g-8vmr-9782)
(affected through 12.3.0) and the
[JPEG comment/ICC encoder overflow](https://github.com/python-pillow/Pillow/security/advisories/GHSA-g7cr-3p24-7wf7)
(9.4.0–12.3.0). These advisories do not establish exploitability here: production
code does not load arbitrary image files or preserve supplied ICC metadata.
The capture helper uses ImageGrab, RGB conversion, thumbnail resizing and JPEG
encoding; live capture remains blocked by the CLI.

The [13.0.0 release notes](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html)
remove Python 3.10 support and several unused APIs. This module targets Python
3.12 and does not use those removed APIs. Its conversion to RGB precedes resizing,
so the changed RGBA/LA resize optimization is not used. The lock was regenerated
with the existing uv 0.11.7, preserving lock revision 3 and every non-Pillow package
record, including pytest. No runtime source or capture policy changed.

Observed offline on macOS ARM64/Python 3.12.14: the original 60 tests passed on
12.3.0; adding six synthetic-image cases yielded 66 passes on both versions.
The new cases cover RGB/RGBA/grayscale conversion, aspect-ratio bounds, no upscaling,
full decoding of generated JPEGs, byte-limit equality, quality fallback and
oversize rejection. Those original cases never called ImageGrab or capture_frame; the existing
capture-denial fixture and CLI rejection tests remain in force. Locked lint,
format, types and lock checks also passed. Test execution used an empty
environment with network, private-home/device reads and source writes denied;
dependency preparation used wheels only, without source builds.

Review follow-up replaces the duplicated conversion/thumbnail test operations
with the actual `capture_frame` path. An explicit synthetic fixture replaces
only `ImageGrab.grab` after the suite's capture-denial guard is installed; it
returns a generated in-memory image. The test checks returned dimensions,
decoded JPEG pixels and unchanged source mode, dimensions and bytes. No desktop
capture is performed, and the CLI rejection remains unchanged. The original
results above describe the earlier test revision. The revised suite passed all
66 cases in 4.05 seconds in a separately prepared combined Pillow 13.0.0 /
pytest 9.1.1 environment; this is cross-update compatibility evidence, not a run
against this branch's own frozen lock. Ruff check/format passed and basedpyright
reported zero errors, warnings or notes with that environment's interpreter.
A separate run against this branch's unchanged frozen lock (Pillow 13.0.0,
pytest 8.4.2, Python 3.12.16) passed all 66 tests in 5.66 seconds, Ruff check/format,
basedpyright (zero errors/warnings/notes), and offline lock validation.
All execution used the restricted offline runner. In disposable source copies,
removing thumbnail resizing failed both oversized-image cases; removing RGB
conversion failed all three cases (source mutation, unsupported RGBA encoding,
and grayscale output). The capture-denial fixture remained byte-identical.

This is API compatibility evidence, not an exploit reproduction, Linux/OBS
qualification, desktop-privacy acceptance or confirmation that GitHub alerts have
closed. Those require their respective later checks. Rollback reverts this pin
and lock together, restoring the old advisory exposure; it does not enable capture.
