#!/usr/bin/env python3
"""Fail-closed production release consistency check.

A published release is complete only when the production feed, checked-in IPK,
SHA256 and GitHub Release asset all agree. Trezor owns current release source;
the older public source tree is not the authority for the published version.
This guard intentionally NEVER repairs or publishes an incomplete release.
"""
import base64
import hashlib
import io
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tarfile
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
REPO = os.environ.get("GITHUB_REPOSITORY", "Evolution-by-Warder/FullHDGlass-Warder-Evolution")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

def load_json(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "warder-release-integrity"}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=25) as response:
        return json.load(response)

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def check():
    feed = json.loads((ROOT / "update-production.json").read_text(encoding="utf-8"))
    version = feed.get("version", "")
    require(isinstance(version, str) and re.fullmatch(r"1\.0\.\d+", version), "Invalid stable feed version")
    name = "enigma2-plugin-skins-fullhdglass_" + version + "_all.ipk"
    package = ROOT / "packages" / name
    require(package.is_file(), "Official IPK missing from main: " + name)
    digest = hashlib.sha256(package.read_bytes()).hexdigest()
    # Inspect the actual published IPK identity instead of the obsolete public source snapshot.
    def member(archive, suffix):
        data = subprocess.check_output(["ar", "p", str(package), archive])
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:*") as stream:
            entries = [item for item in stream.getmembers() if item.name.lstrip("./") == suffix]
            require(len(entries) == 1 and entries[0].isfile(), "IPK member missing or ambiguous: " + suffix)
            return stream.extractfile(entries[0]).read().decode("utf-8").strip()
    control = member("control.tar.gz", "control")
    require("Package: enigma2-plugin-skins-fullhdglass-warder-evolution" in control.splitlines(), "Wrong IPK package identity")
    require("Version: " + version + "-1" in control.splitlines(), "IPK control version differs from the stable feed")
    # WARDER SIMPLE stores the native runtime in its control envelope; the
    # signed manifest binds the published package and version to the exact bytes.
    signed = feed.get("warder_signature", {})
    manifest_bytes = base64.b64decode(signed.get("manifest_b64", ""), validate=True)
    signature_bytes = base64.b64decode(signed.get("podpis_b64", ""), validate=True)
    manifest = json.loads(manifest_bytes)
    require(len(signature_bytes) == 64 and manifest.get("projekt") == REPO and
            manifest.get("balik") == "enigma2-plugin-skins-fullhdglass-warder-evolution" and
            manifest.get("verzia") == version and manifest.get("verzia_balika") == version + "-1" and
            manifest.get("sha256") == digest and manifest.get("kanal") == "stable", "Signed feed identity differs")
    require(feed.get("sha256") == digest, "Production feed checksum differs from official IPK")
    expected_url = "https://raw.githubusercontent.com/" + REPO + "/main/packages/" + name
    require(feed.get("package_url") == expected_url, "Production feed URL is incorrect")
    checksum_file = package.with_name(name + ".sha256")
    require(checksum_file.is_file(), "Release checksum file is missing")
    require(digest in checksum_file.read_text(), "Checksum file does not match published IPK")
    release = load_json("https://api.github.com/repos/" + REPO + "/releases/tags/v" + version)
    require(not release.get("draft") and not release.get("prerelease"), "Official release is draft/prerelease")
    asset = next((a for a in release.get("assets", []) if a.get("name") == name), None)
    require(asset and asset.get("size") == package.stat().st_size, "GitHub Release asset missing or differs in size")
    require(asset.get("digest") == "sha256:" + digest, "GitHub Release asset differs from the verified raw IPK")
    check_asset = next((a for a in release.get("assets", []) if a.get("name") == name + ".sha256"), None)
    require(check_asset is not None, "GitHub Release checksum asset is missing")
    require(check_asset.get("digest") == "sha256:" + hashlib.sha256(checksum_file.read_bytes()).hexdigest(),
            "GitHub Release checksum asset differs from the raw sidecar")
    for name, blob in (("manifest.json", manifest_bytes), ("manifest.sig", signature_bytes)):
        item = next((a for a in release.get("assets", []) if a.get("name") == name), None)
        require(item and item.get("digest") == "sha256:" + hashlib.sha256(blob).hexdigest(),
                "Signed feed metadata differs from immutable Release: " + name)
    print("PASS: production feed, IPK identity and bytes, SHA256, signed metadata, official tag and Release assets:", version)

if __name__ == "__main__":
    try:
        check()
    except (AssertionError, OSError, ValueError, urllib.error.URLError) as exc:
        print("RELEASE INCOMPLETE:", exc, file=sys.stderr)
        sys.exit(1)
