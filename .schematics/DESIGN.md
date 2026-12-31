# Schematic drawing conventions

## Purpose
Static engineering evidence/design sheets continuing sheets 05/06; no application UI.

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
The source index links the original publications. Historical generated PNG labels yield to updated paired notes.
