from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import time

import pytest

from activity_models import ActivityEvent
from runtime import ActivityBroker, RunConfig
from tests.test_broker import CALL, CANARIES, SESSION as HERMES_SESSION
from furbomek_stream import observer
from tests.test_character import SESSION, FixedClock, append, incoming, source

ROOT = Path(__file__).resolve().parents[3]


def test_real_broker_snapshots_reach_godot_control_and_reconnect(tmp_path: Path) -> None:
    godot = os.environ.get("FURBOMEK_GODOT")
    if not godot:
        pytest.skip("FURBOMEK_GODOT is required for actual Godot consumer qualification")
    spool = source(tmp_path)
    output = tmp_path / "output"
    broker = ActivityBroker(RunConfig(spool, tmp_path / "profile", output, character_session=SESSION), FixedClock())
    now_ms = int(time.time() * 1000)
    fixtures = [
        incoming(0, "idle", now=now_ms, ttl=30000),
        incoming(1, now=now_ms, ttl=30000),
        incoming(2, "speaking", utterance="fixture-a", now=now_ms, ttl=30000),
        incoming(3, "interrupted", cancel_of="fixture-a", now=now_ms, ttl=30000),
        incoming(4, "error", now=now_ms, ttl=30000),
    ]
    for event in fixtures:
        append(spool, event)
        broker.step(now_ms)
        shutil.copyfile(output / "activity.json", output / f"case-{event.seq}.json")
    with spool.open("ab") as stream:
        stream.write(b"malformed\n")
    broker.step(now_ms + 1)
    shutil.copyfile(output / "activity.json", output / "case-5.json")
    broker.reader.close()
    run_control(godot, output)


@pytest.mark.parametrize("outcome", ["IDLE", "INTERRUPTED", "ERROR"])
def test_scoped_hooks_reach_read_only_control(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, outcome: str) -> None:
    godot = os.environ.get("FURBOMEK_GODOT")
    if not godot:
        pytest.skip("FURBOMEK_GODOT is required for actual Godot consumer qualification")
    root = tmp_path.resolve()
    root.chmod(0o700)
    spool = root / "events.jsonl"
    spool.touch(mode=0o600)
    monkeypatch.setenv("FURBOMEK_ACTIVITY_SPOOL", str(spool))
    output = root / "broker"
    public = root / "consumer"
    public.mkdir(mode=0o700)
    broker = ActivityBroker(RunConfig(spool, root / "profile", output, hermes_session=HERMES_SESSION))
    sequences: list[int] = []

    def snapshot(expected: str) -> None:
        broker.step(time.time_ns() // 1_000_000)
        raw = (output / "activity.json").read_bytes()
        document = ActivityEvent.model_validate_json(raw)
        assert document.payload.status == expected
        assert document.audience == document.sensitivity == "public"
        assert document.payload.screen.state == "offline"
        assert all(value.encode() not in raw for value in (HERMES_SESSION, CALL, *CANARIES, str(root)))
        assert not sequences or document.seq > sequences[-1]
        (public / f"case-{len(sequences)}.json").write_bytes(raw)
        sequences.append(document.seq)

    try:
        observer.on_session_start(session_id=HERMES_SESSION)
        observer.on_pre_llm_call(session_id=HERMES_SESSION, prompt=CANARIES[0])
        observer.on_session_end(session_id="other-session", failed=True)
        snapshot("THINKING")
        observer.on_pre_approval(session_key="default", session_id=HERMES_SESSION)
        snapshot("AWAITING APPROVAL")
        observer.on_post_approval(session_key="default", session_id=HERMES_SESSION)
        snapshot("IDLE")
        observer.on_pre_tool_call(
            tool_name="browser_type", args={"text": CANARIES[0]}, session_id=HERMES_SESSION, tool_call_id=CALL
        )
        snapshot("ACTING")
        observer.on_session_end(
            session_id=HERMES_SESSION,
            failed=outcome == "ERROR",
            interrupted=outcome == "INTERRUPTED",
            error=CANARIES[1],
        )
        snapshot(outcome)
        assert broker.snapshot.privacy.latched
    finally:
        broker.reader.close()
    run_control(godot, public, outcome)


def run_control(godot: str, output: Path, *arguments: str) -> None:
    result = subprocess.run(
        [
            godot,
            "--headless",
            "--path",
            str(ROOT / "tools/kinect2/godot"),
            "--script",
            "res://character_fixture_runner.gd",
            "--",
            str(output),
            *arguments,
        ],
        check=False,
        capture_output=True,
        text=True,
        timeout=20,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "CHARACTER CONTROL FIXTURES PASS" in result.stdout
    assert "SCRIPT ERROR" not in result.stderr
    for line in result.stdout.splitlines():
        if line.startswith("CHARACTER CONTROL "):
            print(line)  # noqa: T201 - Fixed fixture timing evidence is intentionally included in CI logs.
