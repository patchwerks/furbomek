---
created: 2026-12-31T17:50:00Z
branch: dependabot/npm_and_yarn/npm_and_yarn-6c73062fce
author: patchWERKS / Cursor Grok
status: active
---
# Glob 13.0.7 dependency admission

Reviewed baseline/admission update for [Dependabot PR 59](https://github.com/patchwerks/furbomek/pull/59).
The [qualification cleanup](ci-qualification-cleanup-2026-11-06.md) requires a
separately reviewed accepted-commit update before a dependency change can pass
the extension-viewer byte comparison. This record admits that update. It does
not merge the pull request, close any issue, or authorize deployment.

## Justification

Admit the glob patch bump from 13.0.6 to 13.0.7. The upstream change is the
abort-signal fix that stops walking after signal abort. The lockfile integrity
`sha512-wfsFgXQ8A3SEI9XGf7Nl3Y9l7ffSrGh7SUCT7vU/2CzYPep9kjxAn1S40F9OPKxAMGCVl7HtNlJhrCJUeUq83g==`
matches the npm registry metadata for `glob@13.0.7`
(`https://registry.npmjs.org/glob/-/glob-13.0.7.tgz`).

## Lockfile restoration

Dependabot rewrote `package-lock.json` from the repository's stored CRLF line
endings to LF. The admitted lockfile restores CRLF and keeps only the reviewed
`node_modules/glob` version, resolved URL and integrity change. With those three
fields, the file is otherwise byte-identical to `package-lock.json` on current
main. Root and server manifests, the server lockfile and `tools/ci` are unchanged.

The restored lockfile is committed at
`9271dec7f139748d0dd68572cfc74ab87a7243f3`. The
[extension viewer workflow](../../.github/workflows/extension-viewer.yml) pins
trusted checkout and recorded enforcement identity to that commit, replacing
`63184419ab5c5437ffc37028ba7829ae53c4f289`.

## Remaining gates

Hosted Node 22 and Node 26 viewer qualification, other exact-head checks and
independent review remain pending until they actually run. This admission does
not expand prior glob/minimatch residual dispositions beyond the reviewed patch,
and it does not grant live, hardware or merge authority.

## Changelog

- 2026-12-31T17:50:00Z: Recorded the reviewed glob 13.0.7 lockfile restoration
  and accepted-commit pin update for PR 59.
