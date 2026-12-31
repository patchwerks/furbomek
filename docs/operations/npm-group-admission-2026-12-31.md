---
created: 2026-12-31T18:10:00Z
branch: dependabot/npm_and_yarn/npm_and_yarn-4dd2397a25
author: patchWERKS / Cursor Grok
status: active
---
# npm_and_yarn group dependency admission

Reviewed baseline/admission update for [Dependabot PR 68](https://github.com/patchwerks/furbomek/pull/68).
The [qualification cleanup](ci-qualification-cleanup-2026-11-06.md) requires a
separately reviewed accepted-commit update before a dependency change can pass
the extension-viewer byte comparison. This record admits that update. It does
not merge the pull request, close any issue, or authorize deployment.

## Justification

Admit the npm_and_yarn group of eight indirect updates: `vite` 8.3.5 to 8.4.6,
`ws` 8.22.1 to 8.23.4, `node-forge` 1.4.3 to 1.7.0, `cross-spawn` 7.0.6 to
7.1.2, `semver` 7.8.5 to 7.8.6, `js-yaml` 4.3.2 to 4.3.3, `terser` 5.51.2 to
5.51.4, and `postcss-selector-parser` 7.1.7 to 7.2.1. Several of those releases
are security or denial-of-service fixes. Every changed integrity hash matches
the npm registry metadata, and every changed tarball URL is on
`https://registry.npmjs.org/`.

## Semantic lockfile review

The Dependabot lockfile was compared with current main after ignoring line
endings. Root and server manifests, the server lockfile and `tools/ci` are
unchanged. Every changed package record belongs to the eight bumps or to a
legitimate transitive consequence of those bumps:

- `vite` 8.4.6 requires `postcss` `^8.5.35` and `rolldown` `~1.6.0`, and adds
  optional `napi-windows-process-start-time` `^0.1.0`.
- `postcss` 8.5.32 to 8.5.35 raises `source-map-js` from 1.2.2 to 1.3.0.
- `postcss-selector-parser` 7.2.1 drops the `cssesc` dependency, so
  `node_modules/cssesc` is removed.
- Nuxt still peers `rolldown` `~1.2.1`, so the existing top-level `rolldown`
  1.2.16 tree remains and is marked `peer`. Vite nests `rolldown` 1.6.0 and its
  platform bindings, including the new optional `@rolldown/binding-wasm32-wasi`
  1.6.0 package.

No changed or added record uses a non-registry tarball. No new
`hasInstallScript` lockfile flag appears. `cross-spawn@7.1.2` publishes a
`prepare: husky` script that 7.0.6 did not have; the published tarball contains
only `LICENSE`, `README.md`, `index.js`, `lib/` and `package.json`, with no
husky files and no `preinstall`/`install`/`postinstall` hook.
`napi-windows-process-start-time@0.1.0` is optional, Windows-only, and has no
install script. Existing `prepare`/`prepublish` scripts on `terser`,
`postcss-selector-parser` and `node-forge` were already present on the previous
accepted versions.

## Lockfile restoration

Dependabot rewrote `package-lock.json` from the repository's stored CRLF line
endings to LF. The admitted lockfile restores CRLF and keeps the reviewed
dependency content from the Dependabot commit. After that restoration,
`package-lock.json` is byte-comparable with main except for the reviewed
package-record changes.

The restored lockfile is committed at
`2389851b7d1351daada6532275f637d7a34c512f`. The
[extension viewer workflow](../../.github/workflows/extension-viewer.yml) pins
trusted checkout and recorded enforcement identity to that commit, replacing
`9271dec7f139748d0dd68572cfc74ab87a7243f3`.

## Why the pin is not a current or future main SHA

The workflow checks out the pinned commit and byte-compares the candidate
manifests and lockfiles against that tree. Qualification on this pull request
therefore needs a pin whose `package-lock.json` already contains the admitted
bytes. Current main, including squash commit
`84b71e29abf25dd923a1bc33743d3091b8030776`, still stores the previous accepted
lockfile, so pinning main would fail `cmp`. The squash commit that will exist
on main after this pull request merges is unknown until merge, so its SHA
cannot be written into the workflow beforehand. The same constraint applied to
PR 59, whose pin `9271dec7f139748d0dd68572cfc74ab87a7243f3` is the CRLF
restoration commit from that pull request branch and is not an ancestor of
current main.

## Remaining gates

Hosted Node 22 and Node 26 viewer qualification, other exact-head checks and
independent review remain pending until they actually run. This admission does
not grant live, hardware or merge authority.

## Changelog

- 2026-12-31T18:10:00Z: Recorded the reviewed npm_and_yarn group lockfile
  restoration and accepted-commit pin update for PR 68.
