---
created: 2026-09-22T00:00:17Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Sheet 05 — Furby audio and coupled motion

[Open the drawing](05-furby-audio-mechanism.svg) · [Hardware record](../docs/hardware/hardware.json) · [Audio plan](../PLAN.md#25-factory-audio-and-speaker-evidence)

## A / Modified head

**Owner-reported.** A small external Bluetooth speaker is attached beneath
the head. This identifies the local speaker and its location. Its pairing,
power source, playback latency and current audio routing are unverified.
The separate yellow deck uses four AA cells and one active pair of leads to
the head. The owner reports that the eyes, ears and beak move together and
that the knob changes speed. There is no evidence that this pair carries
speaker audio.

**Inferred.** The deck and coupled motion are consistent with reversible
motor drive. The [head integration plan](../docs/hardware/head-integration-plan.md)
requires tracing the pair to its termination before pursuing
[direct drive](08-head-direct-drive.md). Stop that design if the leads end
at other electronics. The generation, cam phase, position feedback
and any remaining factory audio circuit are **TBD** [120].

## B / Patent comparison

The [patent index](reference/README.md#furby-patent-family-comparison-not-exact-unit-identification)
links the original publications and their provenance. Bracketed numbers refer
to blocks on this sheet. The 1998-era drawings illustrate one mechanism
family. They cannot identify the parts inside the modified head.

- **Speech.** [US6544098B1, Fig. 46](https://patentimages.storage.googleapis.com/82/75/e2/13a4a9268abff4/US6544098.pdf)
  describes an information processor [101], D0–D3 data and CTS handshaking
  [102], and a TI TSP50C04 speech coprocessor [103]. Its linear predictive
  coding (LPC) synthesizer uses speed, pitch and speech data from “say”
  tables. Its internal 10-bit DAC drives a **32 Ω speaker** [104]. The
  patent does not establish a separate amplifier IC or any speaker rating
  for this robot.
- **Motion.** [US6149490A](https://patents.google.com/patent/US6149490A/en)
  and [US6497607B1](https://patents.google.com/patent/US6497607B1/en)
  describe motor drive [111], a reversible motor [112] and gears driving
  cams on a common shaft [113]. The linkages coordinate the eyes, lids,
  beak, ears and body [114]. In US6149490A an optical counter reads a
  slotted gear wheel [115] and reports counts to the controller. A switch
  establishes the count reference. Neither sensor is confirmed here.

The [Adopt-a-Furby repair guide](https://www.adoptafurby.com/furbyinfo/speaker.php)
reports a 32 Ω, 0.25 W speaker in a combined speaker and tickle-sensor
assembly about 40 mm across, with a shared four-wire connector. Those values
apply to its example. The [Adafruit 2012 teardown](https://learn.adafruit.com/furby-2012-teardown?view=all)
shows a removable speaker connection in another generation. Neither source
establishes the installed pinout, load or dimensions.

## C / Proposed speech and gesture timing

[Hermes owns conversation and tool requests](../PLAN.md#44-canonical-speech-and-audio-plane-jabberwerk).
The [jabberWERK speech design](../docs/research/voice-and-speech.md) assigns
synthesis [131], decoded PCM audio and a single timestamped timeline [132]
to jabberWERK. The proposed consumers have different roles.

| Destination | Input and limit |
|---|---|
| OBS [133] | Program audio and recording use the timed PCM. |
| Local playback [134] | Play the same audio through a qualified output. Measure delay at the speaker. Bluetooth playback cannot set the clock. |
| Character broker [135] | Deliver energy, viseme and cancellation events to the avatar and face adapter. Preserve the voice and timing across avatar failover. |

A timing event grants no motion authority. Physical gestures would require
separate admission through the guarded control path, bounded presets, local
expiry and STOP. The [recorded controller pair](../docs/hardware/controller-baseline.md)
has no accepted head action. A timed gesture alone cannot establish a
repeatable pose, independent control of facial features or speech sync.

Acceptance requires audible playback and timestamps for OBS, the local
speaker, the avatar and any separately authorized physical response.
Measure skew and verify that interruption cancels queued sound and movement
without replay. The shared clock and physical gesture path remain proposals.

## Factory speaker reuse remains on hold

If the original transducer is still present, leave it disconnected while its
identity, wiring, impedance, drive topology or rating is unknown. Any future
investigation requires separate approval and the following evidence.

1. With power isolated, document markings, connector, conductor colors,
   diameter, depth and mounting. Distinguish the speaker pair from sensor
   lines by continuity.
2. Record DC resistance separately from nominal impedance. Determine whether
   the drive is single-ended or bridged. Never ground an unknown bridge
   output with an earth-referenced scope clip.
3. Qualify the amplifier on a dummy load first. Record differential voltage,
   RMS level, temperature and distortion under current-limited conditions.
   Start any approved transducer test at low level. Never drive it from GPIO.
4. As a calculation only, 0.25 W into a resistive 32 Ω load gives about
   2.83 V RMS and 88 mA RMS. These figures establish no operating limit for
   an unidentified speaker. A class-D module working into a different load
   does not qualify it here.

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Separated the reported Bluetooth speaker and coupled motion from the patent comparison and proposed speech clock.
