# pyright: reportImportCycles=false
"""Durable activity broker runtime loop."""

from __future__ import annotations

import os
import stat
from dataclasses import replace
from pathlib import Path

import runtime as runtime_module
from activity_models import BrokerState, HermesState, ScreenState
from character_state import CharacterState, apply_character, expire
from cursor import CursorSnapshot, IncrementalSpoolReader, PollResult
from persistence import (
    HERMES_CHECKPOINT_VERSION,
    Checkpoint,
    RuntimeSnapshot,
    load_checkpoint,
    load_hermes_binding,
    published_sequences,
    restore_snapshot,
    save_checkpoint,
    save_hermes_binding,
)
from privacy import (
    PrivacyState,
    apply_privacy_event,
    mark_uncertain,
    observe_generation,
)
from publisher import publish
from reducer import apply_event, apply_hermes, expire_hermes, idle_state, refresh_timeline
from runtime import ACTIVE_FRAME_MS, HEARTBEAT_MS, Clock, RunConfig, SystemClock
from screen import (
    SCREEN_RING,
    CapturedFrame,
    DesktopHealth,
    ScreenPolicy,
)
from window_capture import NativeWindowCapture
from window_consent import WindowConsentStore
from window_runtime import app_window_ready, capture_app_window_candidate, screen_state


class ActivityBroker:
    """Own incremental consumption, privacy state, and publication cadence."""

    config: RunConfig
    clock: Clock
    snapshot: RuntimeSnapshot
    reader: IncrementalSpoolReader
    checkpoint_path: Path
    frame: CapturedFrame | None
    filename: str
    last_capture_ms: int
    last_publish_ms: int
    last_screen: ScreenState | None

    def __init__(self, config: RunConfig, clock: Clock | None = None) -> None:
        """Restore durable state and prepare one broker run."""
        if not any(config.screen_policy is policy for policy in (ScreenPolicy.OFF, ScreenPolicy.APP_WINDOW)):
            message = "broker capture requires explicit off or app-window policy"
            raise ValueError(message)
        _validate_hermes_config(config)
        self.config = config
        self.clock = clock or SystemClock()
        self.config.out_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        checkpoint_path = self.config.out_dir / "activity.state.json"
        checkpoint, has_history = _load_run_checkpoint(config, checkpoint_path)
        output_publication, output_screen = published_sequences(self.config.out_dir)
        if checkpoint is None:
            now_ms = self.clock.now_ms()
            self.snapshot = RuntimeSnapshot(
                CursorSnapshot(None, 0),
                BrokerState.initial(now_ms),
                PrivacyState.initial(checkpoint_valid=False),
                output_publication,
                output_screen,
            )
        else:
            restored = restore_snapshot(checkpoint)
            self.snapshot = replace(
                restored,
                publication_seq=max(restored.publication_seq, output_publication),
                screen_seq=max(restored.screen_seq, output_screen),
            )
        self.snapshot = _bind_hermes(self.config, self.snapshot, has_history)
        self.reader = IncrementalSpoolReader(
            self.config.spool, self.snapshot.cursor, require_private=self.snapshot.broker.hermes is not None
        )
        character = self.snapshot.broker.character
        if (
            self.config.character_session is not None
            and character is not None
            and character.session != self.config.character_session
        ):
            msg = "a different character session requires a fresh private output directory"
            raise ValueError(msg)
        if self.config.character_session is not None and character is None:
            character = CharacterState(session=self.config.character_session)
            if has_history:
                # Existing output without its atomic checkpoint cannot prove cancellations.
                character = character.model_copy(update={"phase": "error", "exhausted": True})
        self.snapshot = replace(self.snapshot, broker=replace(self.snapshot.broker, character=character))
        self.checkpoint_path = checkpoint_path
        self.frame = None
        self.filename = f"hermes-screen-{self.snapshot.screen_seq % SCREEN_RING}.jpg"
        self.last_capture_ms = 0
        self.last_publish_ms = 0
        self.last_screen = None
        self.window_store: WindowConsentStore | None = None
        self.window_capture: NativeWindowCapture | None = None
        self.window_nonce: str = ""
        self.window_generation: int = 0
        self.frame_generation: int = 0
        if self.config.screen_policy is ScreenPolicy.APP_WINDOW:
            self.window_store = WindowConsentStore(self.config.profile_home, self.config.out_dir)
            boot = self.window_store.boot()
            self.window_nonce = boot.boot_nonce
            self.window_generation = boot.generation
            self.window_capture = runtime_module.NativeWindowCapture(self.config.profile_home)
        if self.config.screen_policy is ScreenPolicy.OFF:
            runtime_module.invalidate_frames(self.config.out_dir)
        if self.snapshot.broker.hermes is not None:
            save_checkpoint(self.checkpoint_path, self.snapshot)

    def run(self) -> None:
        """Run the bounded poll/publish loop."""
        try:
            while True:
                now_ms = self.clock.now_ms()
                self.step(now_ms)
                if self.config.once:
                    return
                self.clock.sleep(0.12)
        finally:
            self.reader.close()
            if self.window_capture is not None:
                self.window_capture.close()
            if self.window_store is not None:
                with self.window_store.locked():
                    consent = self.window_store.read_locked()
                    if consent is not None and consent.boot_nonce == self.window_nonce:
                        self.window_store.revoke_locked()

    def step(self, now_ms: int) -> None:
        """Poll, reduce, capture, and publish one deterministic cycle."""
        if self.window_store is not None:
            with self.window_store.locked():
                self._step_locked(now_ms)
        else:
            self._step_locked(now_ms)

    def _step_locked(self, now_ms: int) -> None:
        """Serialize app-window publication with operator revocation."""
        previous = self.snapshot.broker
        if previous.character is not None or previous.hermes is not None:
            _require_private_character_state(
                self.config.out_dir, self.checkpoint_path, unaliased=previous.hermes is not None
            )
        result = self.reader.poll()
        if previous.hermes is not None:
            poll_finished_ms = self.clock.now_ms()
            now_ms = max(now_ms, poll_finished_ms)
        self.consume(result, now_ms)
        if previous.hermes is None:
            self.snapshot = replace(self.snapshot, broker=idle_state(self.snapshot.broker, now_ms))
        character = self.snapshot.broker.character
        if character is not None:
            self.snapshot = replace(
                self.snapshot, broker=replace(self.snapshot.broker, character=expire(character, now_ms))
            )
        health = self.health()
        self.snapshot = replace(
            self.snapshot,
            privacy=observe_generation(self.snapshot.privacy, health.generation if health.alive else None),
        )
        if self._capture_due(now_ms, health):
            self._capture_candidate(health, now_ms)
        screen = screen_state(self, max(now_ms, self.clock.now_ms()), health)
        self.snapshot = replace(self.snapshot, broker=refresh_timeline(self.snapshot.broker, now_ms))
        if (
            self.config.once
            or self.last_screen != screen
            or previous.character != self.snapshot.broker.character
            or (
                previous.hermes is not None
                and replace(previous, hermes=None) != replace(self.snapshot.broker, hermes=None)
            )
            or now_ms - self.last_publish_ms >= HEARTBEAT_MS
        ):
            output_seq, _ = published_sequences(self.config.out_dir)
            next_seq = max(self.snapshot.publication_seq, output_seq) + 1
            broker = replace(self.snapshot.broker, seq=next_seq, shutter=self.snapshot.privacy.latched)
            self.snapshot = replace(self.snapshot, broker=broker, publication_seq=next_seq)
            public_broker = broker if self.config.character_session is not None else replace(broker, character=None)
            if broker.hermes is not None:
                save_checkpoint(self.checkpoint_path, self.snapshot)
            publish(public_broker, now_ms, screen, self.config.out_dir)
            self.last_publish_ms = now_ms
            self.last_screen = screen
            if broker.hermes is not None:
                return
        save_checkpoint(self.checkpoint_path, self.snapshot)

    def consume(self, result: PollResult, now_ms: int) -> None:
        """Apply one spool poll to broker, character, and privacy state."""
        privacy = self.snapshot.privacy
        if not result.readable or result.gap or result.uncertain:
            privacy = mark_uncertain(privacy)
        broker = self.snapshot.broker
        uncertain = not result.readable or result.gap or result.uncertain
        if uncertain and broker.character is not None:
            broker = replace(broker, character=expire(broker.character, now_ms, uncertain=True))
        broker = expire_hermes(broker, now_ms, uncertain=uncertain)
        if broker.hermes is not None and broker.hermes.failed:
            privacy = mark_uncertain(privacy)
        for event in result.events:
            if broker.hermes is not None:
                broker, accepted = apply_hermes(broker, event, now_ms)
                if accepted or (event.kind == "tool" and event.phase == "running"):
                    privacy = apply_privacy_event(privacy, event)
                continue
            if event.kind == "character":
                if not uncertain and broker.character is not None and event.character is not None:
                    broker = replace(broker, character=apply_character(broker.character, event.character, now_ms))
                continue
            broker = apply_event(broker, event, now_ms)
            privacy = apply_privacy_event(privacy, event)
        self.snapshot = replace(self.snapshot, broker=broker, privacy=privacy, cursor=result.cursor)

    def health(self) -> DesktopHealth:
        """Read the selected capture profile health through the runtime seam."""
        if self.config.screen_policy is ScreenPolicy.OFF:
            return DesktopHealth(alive=False, env={}, generation=None)
        return runtime_module.desktop_health(self.config.profile_home)

    def _capture_due(self, now_ms: int, health: DesktopHealth) -> bool:
        return (
            self.config.screen_policy is ScreenPolicy.APP_WINDOW
            and health.alive
            and app_window_ready(self)
            and now_ms - self.last_capture_ms >= ACTIVE_FRAME_MS
        )

    def _capture_candidate(self, health: DesktopHealth, now_ms: int) -> None:
        capture_app_window_candidate(self, health, now_ms)


def _require_private_character_state(
    directory: Path, checkpoint: Path, *, strict_checkpoint: bool = True, unaliased: bool = False
) -> None:
    """Reject insecure authority evidence instead of repairing operator paths."""
    permission_mask = 0o077 if strict_checkpoint else 0o022
    metadata = directory.lstat()
    if not stat.S_ISDIR(metadata.st_mode) or metadata.st_uid != os.getuid() or metadata.st_mode & permission_mask:
        msg = "character output directory must be a private current-UID directory"
        raise ValueError(msg)
    try:
        metadata = checkpoint.lstat()
    except FileNotFoundError:
        return
    if unaliased and metadata.st_nlink != 1:
        msg = "Hermes authority requires a private unaliased file"
        raise ValueError(msg)
    if not stat.S_ISREG(metadata.st_mode) or metadata.st_uid != os.getuid() or metadata.st_mode & permission_mask:
        msg = "character checkpoint must be a private current-UID regular file"
        raise ValueError(msg)


def _validate_hermes_config(config: RunConfig) -> None:
    if config.hermes_session is None:
        return
    if config.screen_policy is not ScreenPolicy.OFF:
        msg = "Hermes bound mode requires screen policy off"
        raise ValueError(msg)
    if config.character_session is not None:
        msg = "Hermes and character session modes are mutually exclusive"
        raise ValueError(msg)
    HermesState(session=config.hermes_session, spool=str(config.spool))
    if config.spool != config.spool.resolve() or config.out_dir != config.out_dir.resolve():
        msg = "Hermes spool and output must be canonical absolute paths"
        raise ValueError(msg)


def _bind_hermes(config: RunConfig, snapshot: RuntimeSnapshot, has_history: bool) -> RuntimeSnapshot:
    hermes = snapshot.broker.hermes
    if hermes is not None:
        if config.hermes_session != hermes.session or str(config.spool) != hermes.spool:
            msg = "bound Hermes output requires its original session flag and spool"
            raise ValueError(msg)
        _require_private_character_state(config.spool.parent, config.spool, unaliased=True)
        metadata = config.spool.stat()
        if (metadata.st_dev, metadata.st_ino) != (hermes.device, hermes.inode):
            msg = "Hermes source identity changed across restart"
            raise ValueError(msg)
        if metadata.st_size < snapshot.cursor.offset:
            msg = "Hermes source continuity lost across restart"
            raise ValueError(msg)
        return snapshot
    if config.hermes_session is None:
        return snapshot
    if has_history or snapshot.broker.character is not None:
        msg = "Hermes binding requires fresh private output without history"
        raise ValueError(msg)
    reader = IncrementalSpoolReader(config.spool, CursorSnapshot(None, 0), require_private=True)
    try:
        result = reader.poll()
        metadata = config.spool.lstat() if result.readable else None
        if (
            metadata is None
            or result.uncertain
            or result.gap
            or metadata.st_size != 0
            or metadata.st_ino != result.cursor.inode
            or metadata.st_nlink != 1
        ):
            msg = "Hermes binding requires an existing empty private regular spool"
            raise ValueError(msg)
    finally:
        reader.close()
    hermes = HermesState(
        session=config.hermes_session, spool=str(config.spool), device=metadata.st_dev, inode=metadata.st_ino
    )
    save_hermes_binding(config.out_dir / "activity.hermes.binding.json", hermes)
    return replace(snapshot, cursor=result.cursor, broker=replace(snapshot.broker, hermes=hermes))


def _hermes_identity(state: HermesState) -> tuple[str, str, int, int]:
    return state.session, state.spool, state.device, state.inode


def _load_run_checkpoint(config: RunConfig, checkpoint_path: Path) -> tuple[Checkpoint | None, bool]:
    """Validate the selected mode before restoring any persisted authority."""
    _require_private_character_state(
        config.out_dir,
        checkpoint_path,
        strict_checkpoint=config.character_session is not None or config.hermes_session is not None,
        unaliased=config.hermes_session is not None,
    )
    has_history = checkpoint_path.exists() or (config.out_dir / "activity.json").exists()
    checkpoint = load_checkpoint(checkpoint_path)
    hermes = checkpoint.broker.hermes if checkpoint is not None else None
    if checkpoint is not None and checkpoint.broker.character is not None:
        _require_private_character_state(config.out_dir, checkpoint_path)
    marker = config.out_dir / "activity.hermes.binding.json"
    if not marker.exists() and not marker.is_symlink():
        if hermes is not None:
            msg = "bound Hermes checkpoint requires its immutable binding marker"
            raise ValueError(msg)
        return checkpoint, has_history
    _require_private_character_state(config.out_dir, checkpoint_path)
    binding = load_hermes_binding(marker)
    if (
        checkpoint is None
        or checkpoint.version != HERMES_CHECKPOINT_VERSION
        or hermes is None
        or _hermes_identity(hermes) != _hermes_identity(binding)
        or config.hermes_session != binding.session
        or str(config.spool) != binding.spool
    ):
        msg = "Hermes marker requires its original flag and complete matching checkpoint"
        raise ValueError(msg)
    return checkpoint, has_history
