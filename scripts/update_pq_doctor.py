#!/usr/bin/env python3
"""Regenerate bucket/pq-doctor.json for the latest pq-doctor release.

Reads the release's SHA256SUMS, so the manifest only ever points at
checksummed release archives. Prints the version; exits 0 whether or not
anything changed.
"""
import json
import os
import sys
import urllib.request

REPO = "fakiolinho/pq-doctor"
ARCHES = {
    "64bit": "x86_64-pc-windows-msvc",
    "arm64": "aarch64-pc-windows-msvc",
}
MANIFEST = os.path.join(os.path.dirname(__file__), "..", "bucket", "pq-doctor.json")


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "scoop-bucket-updater"})
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def manifest(version: str, sums: dict) -> dict:
    tag = f"v{version}"
    base = f"https://github.com/{REPO}/releases/download"
    arch = {}
    for scoop_arch, target in ARCHES.items():
        name = f"pq-doctor-{target}.zip"
        if name not in sums:
            sys.exit(f"{name} is missing from {tag}'s SHA256SUMS")
        arch[scoop_arch] = {"url": f"{base}/{tag}/{name}", "hash": sums[name]}
    return {
        "version": version,
        "description": "Post-quantum readiness audit: TLS, SSH, outbound runtimes, databases, Windows Schannel and more, with a fix plan for every layer that is still classical.",
        "homepage": "https://fakiolinho.github.io/pq-doctor/",
        "license": "MIT",
        "architecture": arch,
        "bin": "pq-doctor.exe",
        "checkver": {"github": f"https://github.com/{REPO}"},
        "autoupdate": {
            "architecture": {
                a: {"url": f"{base}/v$version/pq-doctor-{t}.zip"} for a, t in ARCHES.items()
            },
            "hash": {"url": f"{base}/v$version/SHA256SUMS"},
        },
    }


def main() -> int:
    tag = sys.argv[1] if len(sys.argv) > 1 else None
    if not tag:
        rel = json.loads(get(f"https://api.github.com/repos/{REPO}/releases/latest"))
        tag = rel["tag_name"]
    version = tag.lstrip("v")
    sums = {}
    for line in get(f"https://github.com/{REPO}/releases/download/{tag}/SHA256SUMS").decode().splitlines():
        parts = line.split()
        if len(parts) == 2:
            sums[parts[1].lstrip("*")] = parts[0]
    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(manifest(version, sums), f, indent=4)
        f.write("\n")
    print(version)
    return 0


if __name__ == "__main__":
    sys.exit(main())
