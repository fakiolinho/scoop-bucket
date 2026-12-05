# fakiolinho/scoop-bucket

[Scoop](https://scoop.sh) manifests for [pq-doctor](https://github.com/fakiolinho/pq-doctor) and other tools.

```powershell
scoop bucket add fakiolinho https://github.com/fakiolinho/scoop-bucket
scoop install fakiolinho/pq-doctor
```

Upgrade with `scoop update; scoop update pq-doctor`. Works on Windows x64 and ARM64.

| Manifest | What it is |
|---|---|
| [`pq-doctor`](bucket/pq-doctor.json) | Post-quantum readiness audit: TLS, SSH, outbound runtimes, databases, Windows Schannel, IIS and RDP, with a fix plan for every layer that is still classical. [Docs](https://fakiolinho.github.io/pq-doctor/) |

Manifests install the checksummed archives from each project's GitHub Releases. They are regenerated automatically after every release by [`update.yml`](.github/workflows/update.yml), which also installs each one with Scoop on Windows x64 and ARM64.
