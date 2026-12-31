---
created: 2026-12-31T13:17:48Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Turn left and turn right

![Figures 1–6 showing the first tripod of each turn](figures/turns.png)

[Exact nominal targets for figures 1–6](target-maps/turns.svg)

![Figures 7–10 showing the second tripod of each turn](figures/turns-second-phase.png)

[Exact nominal targets for figures 7–10](target-maps/turns-second-phase.svg)

The chassis is drawn fixed and the foot targets move on arcs around its
origin. The black curved arrow indicates requested body yaw. The vendor
uses an 18° default turn parameter, divided across two phases. The [November 23 Mac follow-up](../../docs/hardware/controller-baseline.md#supervised-motion)
used **two firmware executions for one turn request** under one ARM and
one final DISARM. Figures 1–6 show the first execution for each direction.
Figures 7–10 show the second.
The example starts with tripod B swinging from nominal Active after boot.
The left turn follows figures 1–3 then 7–8. The right turn follows
figures 4–6 then 9–10. The starting tripod can differ after other gaits.

| Figure | Phase | A target rotation | B target rotation | Raised |
| --- | --- | ---: | ---: | --- |
| 1 | Left turn start | 0° | 0° | — |
| 2 | B swings on left-turn arc | +4.5° | −2.25° | B |
| 3 | B plants | +9° | −4.5° | — |
| 4 | Right turn start | 0° | 0° | — |
| 5 | B swings on right-turn arc | −4.5° | +2.25° | B |
| 6 | B plants | −9° | +4.5° | — |
| 7 | A swings on left-turn arc | −2.25° | 0° | A |
| 8 | A plants | −4.5° | +4.5° | — |
| 9 | A swings on right-turn arc | +2.25° | 0° | A |
| 10 | A plants | +4.5° | −4.5° | — |

These angles describe nominal foot rotation in the **body frame**.
The historical single-phase tabletop view showed
about **3° counterclockwise** for Turn Left and **3–4° clockwise** for
Turn Right, measured as projected rotation of the tracked chassis.
On 2026-11-23, both cameras showed the installed robot turn left
after three two-phase requests and return toward the starting
heading after three right requests. Individual turns were subtle.
The later setup did not measure absolute yaw.

### November 23 bench evidence

The joint-bench record at local commit
`1414aa3fa91fd88a39c8c9c93d89dc6d77718559`,
`docs/operations/robot-joint-bench-2026-11-21.md`, section
“Two-phase turn follow-up, 2026-11-23”, identifies two supervised
sequences. The first alternated left and right twice after Active.
The second issued three left turns followed by three right turns.
Both cameras covered all eleven command intervals across the two sequences,
and the guard verified DISARM for every command. The comparison establishes
the direction and accumulation of yaw on that setup. It gives no absolute
yaw or endurance measurement.

The Mac gateway candidate was local commit
`bfecba1ec480b4c9e07f656ad029de2f2aefa37d`. These two revisions and the
private recordings were outside the upstream release of these plates.
See the [earlier single-phase tabletop observations](README.md#evidence)
for the separate November 20 comparison.

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Corrected the first-page caption in both the SVG and the reviewed PNG.
