## Before you open this

- [ ] A manifest change for a tool this bucket already carries, or one agreed in an issue: Fixes #

## What this changes

<!-- Which manifest, and why. Version bumps happen automatically every 4 hours; a PR is only needed for other changes. -->

## Checklist

- [ ] Every `url` points at the project's own release, with a matching SHA-256 `hash`.
- [ ] `checkver` and `autoupdate` still find new releases.
- [ ] CI is green: the manifest matches Scoop's schema and installs on Windows x64 and ARM64.
