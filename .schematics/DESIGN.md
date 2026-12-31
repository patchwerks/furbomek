---
created: 2026-12-31T13:17:48Z
branch: work/62-hardware-schematics
author: patchWERKS / Codex
status: active
---
# Schematic drawing conventions

## Purpose
Static engineering evidence and design sheets 01–08. The movement section uses a separate white-background convention.

## Accuracy
Distinguish observed, source-derived, proposed and unknown. Preserve source PDFs. Derived dimensions are not fabrication tolerances; block diagrams are not verified connector wiring.

## Tokens
Background #071116; panel #0b171d; text #d9edf2; signal #2de2e6; muted #71909b. Neutral 2 px boundaries and 2.5 px paths; dashed geometry is inferred/proposed.

## Typography
Berkeley Mono, Ioskeley Mono, Hermit, Caskaydia Cove, ui-monospace, Menlo, monospace. Title 30 px, labels 20 px, body 18 px, notes 14 px, continuing existing SVG tokens. No licensed font is bundled.

## Layout and primitives
1600 x 1000 viewBox; rectangular regions, generous margins. Reuse source note, status, block, path, arrow and dimension primitives. No decorative hardware icons.

## Accessibility
Static selectable text with SVG title/description; no animation. Paths distinguish motor power from logic and show actual flow direction.

## Verification
Parse XML, render through rsvg-convert and inspect PNGs for clipping, collisions and false geometry.

## Limits
Keep the SVG as the editable source for sheets 01–08. For sheets 01–04,
retain the existing PNG paths as direct exports of the SVGs. Render at
1600 × 1000 with the first available listed font. The approved exports used
librsvg 2.63.5, the fontconfig backend and Ioskeley Mono. The macOS CoreText
backend can resolve the same stack to Menlo. Check the rendered type and
layout before registering replacement bytes. Run from this directory.

```sh
PANGOCAIRO_BACKEND=fc rsvg-convert -w 1600 -h 1000 -o 02-onboard-control-electronics.png 02-onboard-control-electronics.svg
```

Inspect the final pixels. Keep the [illustration history](movements/prompts.md)
and [media registry](../docs/hardware/evidence/reviewed-media.sha256) synchronized.
The [publication procedure](../docs/hardware/evidence/README.md) applies to
rendered exports as well as camera evidence. Never embed a source photograph in
an SVG. Link to the reviewed evidence or its written description.

## Changelog

- 2026-12-31 · [#62](https://github.com/patchwerks/furbomek/issues/62) · Defined the source and review process for vector sheets and PNG exports.
