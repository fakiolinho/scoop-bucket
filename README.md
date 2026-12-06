# fakiolinho/scoop-bucket

[![CI](https://github.com/fakiolinho/scoop-bucket/actions/workflows/ci.yml/badge.svg)](https://github.com/fakiolinho/scoop-bucket/actions/workflows/ci.yml) [![Update manifests](https://github.com/fakiolinho/scoop-bucket/actions/workflows/update.yml/badge.svg)](https://github.com/fakiolinho/scoop-bucket/actions/workflows/update.yml)

[Scoop](https://scoop.sh) manifests for [pq-doctor](https://github.com/fakiolinho/pq-doctor) and other tools. Windows x64 and ARM64.

| Manifest | What it is |
|---|---|
| [`pq-doctor`](bucket/pq-doctor.json) | Post-quantum readiness audit: TLS, SSH, outbound runtimes, databases, Windows Schannel, IIS and RDP, with a fix plan for every layer that is still classical. [Docs](https://fakiolinho.github.io/pq-doctor/) |

## Install

Don't have Scoop yet? Install it first (no admin needed):

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
irm get.scoop.sh | iex
```

Then add this bucket and install:

```powershell
scoop bucket add fakiolinho https://github.com/fakiolinho/scoop-bucket
scoop install fakiolinho/pq-doctor
pq-doctor --version
```

## Use

```powershell
pq-doctor            # audit this machine: Schannel, IIS, RDP, PowerShell, runtimes, ...
pq-doctor heal       # the fix plan for every row that isn't post-quantum
pq-doctor probe example.com
```

What each Windows row means: the [host audit guide](https://fakiolinho.github.io/pq-doctor/guides/host-audit/) and the [findings glossary](https://fakiolinho.github.io/pq-doctor/reference/findings/#schannel).

## Upgrade, pin, remove

```powershell
scoop update                    # refresh buckets
scoop update pq-doctor          # upgrade to the latest release
scoop install pq-doctor@0.6.0   # a specific version (built from that release's checksums)
scoop hold pq-doctor            # stay on the current version
scoop uninstall pq-doctor
```

## How this bucket stays current and safe

- **Versions**: there are no bucket releases to track. Each manifest names one pq-doctor version, and the bucket follows pq-doctor's [GitHub Releases](https://github.com/fakiolinho/pq-doctor/releases).
- **Updates**: [`update.yml`](.github/workflows/update.yml) runs every 4 hours (and on demand). It regenerates the manifest from the latest release's `SHA256SUMS`, so it only ever points at checksummed archives, and commits when something changed.
- **Checks on every update and every pull request** ([`ci.yml`](.github/workflows/ci.yml)): each manifest is validated against [Scoop's schema](https://github.com/ScoopInstaller/Scoop/blob/master/schema.json) and must pin every download with a SHA-256, then it's installed with Scoop and run on Windows x64 and ARM64, and Scoop's `checkver` confirms the auto-update rules still find new releases.
- **Verify a download yourself**: every release archive has build provenance; see [Verify a download](https://fakiolinho.github.io/pq-doctor/getting-started/verify/).

## GitLab, GitHub Enterprise, internal mirrors

A Scoop bucket is just a git repository, so it works from any git server, not only github.com. Two things reach the internet:

1. **The bucket itself** (`scoop bucket add` / `scoop update`). Mirror this repository to GitLab, Gitea, Bitbucket, GitHub Enterprise or an internal git server, and add that URL instead:

    ```powershell
    scoop bucket add fakiolinho https://git.example.internal/mirrors/scoop-bucket.git
    ```

2. **The download** in each manifest, which points at github.com releases. If your machines can't reach github.com, copy the release `.zip` files (and `SHA256SUMS`) to an internal file server and change the `url` fields in your mirror's copy of the manifest. Leave the `hash` fields as they are: Scoop checks the download against them, so the files are verified no matter where they come from.

The automatic updates run on GitHub Actions in this repository. A mirror picks them up by syncing from it (most git servers can pull-mirror on a schedule).

## Other ways to install pq-doctor

`install.ps1` for Windows, Homebrew, `cargo`, `.deb`/`.rpm`, and a container image: see [Installation](https://fakiolinho.github.io/pq-doctor/getting-started/installation/).

## Issues

Problems with pq-doctor itself go to [pq-doctor's issues](https://github.com/fakiolinho/pq-doctor/issues/new/choose). Problems with this bucket (a manifest, an install that fails) go to [this repository's issues](https://github.com/fakiolinho/scoop-bucket/issues).

## License

MIT, see [LICENSE](LICENSE).
