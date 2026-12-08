#!/usr/bin/env python3
"""Package the approved, checked-in payload without regenerating its artwork."""
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]


PLUGIN = Path("usr/lib/enigma2/python/Plugins/Extensions/setupGlass17")


def archive(directory, output, payload=False):
    locale = directory / PLUGIN / "locale"
    with output.open("wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as compressed:
        with tarfile.open(fileobj=compressed, mode="w", format=tarfile.GNU_FORMAT) as tar:
            for path in sorted(directory.rglob("*")):
                if "__pycache__" in path.parts or path.suffix in (".pyc", ".pyo"):
                    raise SystemExit("Bytecode must not be packaged: %s" % path)
                # Translation sources stay in Git; ship the receiver-confirmed MO files.
                if payload and path.suffix == ".po":
                    continue
                # Only the English source locale is bundled. All other compiled
                # catalogs are fetched by verified digest when selected.
                if payload and path.suffix == ".mo" and path.is_relative_to(locale):
                    if path.relative_to(locale).parts[0] != "en":
                        continue
                # Never include these four unapproved Warder Menu graphics.
                if payload and path.name.lower() in {
                    "warder_gsu.png", "warder_piconhub.png",
                    "warder_radio.png", "warder_youtube.png",
                }:
                    continue
                entry = tar.gettarinfo(str(path), arcname="./" + path.relative_to(directory).as_posix())
                entry.uid = entry.gid = entry.mtime = 0
                entry.uname = entry.gname = ""
                if entry.isfile():
                    data = path.read_bytes()
                    if payload and path.suffix == ".py":
                        # A constant mtime and an unchanged source length can
                        # validate stale bytecode after a package upgrade.
                        # Keep builds reproducible while invalidating that cache.
                        entry.mtime = int(hashlib.sha256(data).hexdigest()[:8], 16) & 0x7fffffff
                    tar.addfile(entry, io.BytesIO(data))
                else:
                    tar.addfile(entry)
            if payload:
                # This is the *same* pinned source revision from which the
                # catalog SHA-256 inventory was derived.
                revision = subprocess.check_output(
                    ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
                if not re.fullmatch(r"[0-9a-f]{40}", revision):
                    raise SystemExit("Cannot pin language source revision")
                files = {}
                for mo in sorted(locale.glob("*/LC_MESSAGES/*.mo")):
                    lang = mo.parent.parent.name
                    if lang == "en":
                        continue
                    files.setdefault(lang, {})[mo.stem] = hashlib.sha256(mo.read_bytes()).hexdigest()
                manifest = json.dumps(
                    {"schema": 1, "ref": revision, "files": files},
                    sort_keys=True, separators=(",", ":")).encode("utf-8") + b"\n"
                entry = tarfile.TarInfo(
                    "./usr/lib/enigma2/python/Plugins/Extensions/setupGlass17/warder-locale-manifest.json")
                entry.mode = 0o644
                entry.size = len(manifest)
                entry.uid = entry.gid = entry.mtime = 0
                tar.addfile(entry, io.BytesIO(manifest))


def main():
    from warder_ipk_policy import require_approval
    require_approval(ROOT, 'FullHDGlass')
    from bitrate_package import validate_helpers
    validate_helpers(ROOT)
    payload = ROOT / "source/package-root"
    # Factory reset must always have the complete bundled offline icon set.
    graphics = payload / "usr/share/enigma2/hd_glass17"
    bundled = sorted((graphics / "icons_factory").glob("*.png"))
    if len(bundled) != 148:
        raise SystemExit("Stable IPK requires 148 bundled factory icons; found %s" % len(bundled))
    live = graphics / "icons"
    for icon in bundled:
        if not icon.is_file() or not icon.stat().st_size or not (live / icon.name).is_file():
            raise SystemExit("Missing/empty factory or matching live icon: %s" % icon.name)
    from sync_header_version import sync_headers
    sync_headers(payload, check=True)
    control = ROOT / "source/control"
    version = (payload / "usr/lib/enigma2/python/Plugins/Extensions/setupGlass17/version").read_text().strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise SystemExit("A stable release version is required")
    metadata = (control / "control").read_text()
    package_id = next(line.split(":",1)[1].strip() for line in metadata.splitlines() if line.startswith("Package:"))
    assert package_id in ("enigma2-skin-fullhdglass17", "enigma2-plugin-skins-fullhdglass-warder-evolution")
    assert "Version: %s-1\n" % version in metadata
    for name in ("preinst", "postinst", "postrm"):
        assert (control / name).stat().st_mode & 0o111 == 0o111
    prefix = "enigma2-plugin-skins-fullhdglass" if package_id == "enigma2-plugin-skins-fullhdglass-warder-evolution" else "enigma2-skin-fullhdglass-warder-evolution"
    output = ROOT / "packages" / (prefix+"_%s_all.ipk" % version)
    output.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        work = Path(work)
        (work / "debian-binary").write_bytes(b"2.0\n")
        archive(control, work / "control.tar.gz")
        archive(payload, work / "data.tar.gz", payload=True)
        subprocess.run(["ar", "rcsD", str(output), "debian-binary", "control.tar.gz", "data.tar.gz"], cwd=work, check=True)
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_suffix(output.suffix + ".sha256").write_text(digest + "  " + output.name + "\n")
    print(output)
    print(digest)


if __name__ == "__main__":
    main()
