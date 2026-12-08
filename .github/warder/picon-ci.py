"""Shared change scope and RAW verification for the existing FullHDGlass jobs."""
import argparse
import hashlib
import io
import json
import re
import struct
import subprocess
import zipfile
from pathlib import Path

CHANNELS = "assets/warder/downloads/picons/channels/"
MANIFEST, SUMS = CHANNELS + "manifest.json", CHANNELS + "SHA256SUMS"
RAW_URL = "https://raw.githubusercontent.com/Evolution-by-Warder/FullHDGlass-Warder-Evolution/main/" + CHANNELS
# Approved copy-only retirement: 480 exact mirrored archives, 2,029 parts.
# Tree pins cover names, modes and every blob. No live alternative RAW subset is allowed.
RETIRED_MARKER = CHANNELS + "retired.json"
LEGACY_CHANNEL_TREE = "3c3421b5b92adb4d26343b99dab0933eba9b703f"
RETIRED_CHANNEL_TREE = "abe5a9f80af86c18b649bf61376f701f24a366b2"
RETIRED_MARKER_BLOB = "b7215f2ee62a22196981465471c8b1f8a41fb640"
RETIRED_PART_COUNT = 2029

DOWNLOADS = "assets/warder/downloads/"
FULL_RETIRE_BASE_TREE = "a129560858ec679516a6d962686e2d8652d76ac1"
FULL_RETIRE_TREE = "df8eeef94ddfd7819915dacc445f07d5ff5a0671"
FULL_RETIRED_CHANNEL_TREE = "ee113cb177469490e3abe52203632631a7d53ecd"
FULL_RETIRED_MARKER_BLOB = "802752f3829714408864b61638d6bbe05c6758ec"
FULL_RETIRE_DELETIONS = 8335
FULL_RETIRED_PATHS = (
    "picons/cam", "picons/providers", "picons/satellites",
    "canalplus-cz-black.zip",
    "canalplus-cz-transparent.zip",
    "canalplus-cz-white.zip",
    "canalplus-sk-black.zip",
    "canalplus-sk-transparent.zip",
    "canalplus-sk-white.zip",
    "provider-canalplus-black.zip",
    "provider-canalplus-transparent.zip",
    "provider-canalplus-white.zip",
)
PART = re.compile(r"[a-z0-9][a-z0-9._-]*\.zip\.part[0-9]{2}")
HEX = re.compile(r"[a-f0-9]{64}")
REF = re.compile(r"1_0_[0-9A-F]+(?:_[0-9A-F]+){7}\.png")
MAX_PART, MAX_ZIP = 5 * 1024**2, 128 * 1024**2
BLACK, RECENT_COUNT = ("220x132", "channel-black"), 6
MAX_PNG, MAX_PACKED = 512 * 1024, 544 * 1024
ROUTING = {
    "warder-obsah.yml", "verify-radio-release.yml",
    "verify-fullhdglass-integrated-20261122.yml", "verify-channel-canonical-both-clients.yml",
    "verify-openpli-compatibility.yml", "verify-system-screen-compatibility.yml",
    "fullhdglass-stable-1.0.82-preflight.yml", "warder-approved-scope-auto-merge.yml",
}


def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data)


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def changed(base, head):
    return set(git("diff", "--no-renames", "--name-only", "-z", base, head).decode().split("\0")) - {""}


def part_path(path):
    return path.startswith(CHANNELS) and PART.fullmatch(path[len(CHANNELS):])


def tree_object(rev, path):
    return git("rev-parse", "--verify", rev + ":" + path.rstrip("/")).decode("ascii").strip()


def retired_state(rev):
    marker = git("ls-tree", rev, "--", RETIRED_MARKER).decode("ascii")
    if not marker:
        return False
    check(marker == f"100644 blob {RETIRED_MARKER_BLOB}\t{RETIRED_MARKER}\n",
          "Unapproved picon retirement marker")
    check(tree_object(rev, CHANNELS) == RETIRED_CHANNEL_TREE,
          "Retired channel tree differs from the verified inventory")
    return True



def fully_retired_state(rev):
    marker = git("ls-tree", rev, "--", RETIRED_MARKER).decode("ascii")
    if marker != f"100644 blob {FULL_RETIRED_MARKER_BLOB}\t{RETIRED_MARKER}\n":
        return False
    check(tree_object(rev, CHANNELS) == FULL_RETIRED_CHANNEL_TREE,
          "Fully retired channel tree differs from the verified inventory")
    for path in FULL_RETIRED_PATHS:
        check(not git("ls-tree", rev, "--", DOWNLOADS + path),
              "A retired picon archive path is present again: " + path)
    return True


def full_retirement_transition(base, head):
    was_final, is_final = fully_retired_state(base), fully_retired_state(head)
    if not (was_final or is_final):
        return None
    if was_final and is_final:
        return []
    check(not was_final and is_final, "Old picon archives require independent review to restore")
    check(tree_object(base, DOWNLOADS) == FULL_RETIRE_BASE_TREE
          and tree_object(head, DOWNLOADS) == FULL_RETIRE_TREE,
          "Full picon retirement does not match the reviewed endpoint trees")
    paths = changed(base, head)
    deleted = set(git("diff", "--no-renames", "--diff-filter=D", "--name-only", "-z",
                      base, head).decode().split("\0")) - {""}
    check(len(deleted) == FULL_RETIRE_DELETIONS and paths == deleted | {RETIRED_MARKER}
          and all(p.startswith(DOWNLOADS) for p in paths),
          "Full picon retirement must not include unrelated changes")
    return []


def retirement_transition(base, head):
    """Handle pinned retirements only; keep historical RAW checks otherwise."""
    final = full_retirement_transition(base, head)
    if final is not None:
        return final
    was_retired = retired_state(base)
    is_retired = retired_state(head)
    if not (was_retired or is_retired):
        return None
    if was_retired == is_retired:
        # Both endpoints pin the entire frozen channel subtree.
        return []
    legacy = head if was_retired else base
    check(tree_object(legacy, CHANNELS) == LEGACY_CHANNEL_TREE,
          "Legacy channel tree differs from the verified inventory")
    paths = changed(base, head)
    parts = {p for p in paths if part_path(p)}
    check(len(parts) == RETIRED_PART_COUNT and paths == parts | {MANIFEST, SUMS, RETIRED_MARKER},
          "Retirement/rollback cannot include unrelated changes")
    if not was_retired:
        return []
    # Exact inverse is supported. Exempt only the already-known Git blobs
    # named in the restored, independently pinned legacy channel tree.
    rows = git("ls-tree", "-z", legacy + ":" + CHANNELS.rstrip("/")).decode().split("\0")
    restored = {}
    for entry in rows:
        if entry:
            meta, name = entry.split("\t", 1)
            path = CHANNELS + name
            mode, kind, oid = meta.split()
            if path in parts:
                check(mode == "100644" and kind == "blob", "Unexpected legacy rollback entry")
                restored[path] = oid
    check(set(restored) == parts, "Incomplete exact legacy rollback objects")
    return [(restored[p], p) for p in sorted(parts)]


def classify(paths):
    lanes = set()
    for path in paths:
        leaf = path.rsplit("/", 1)[-1]
        lower = path.lower()
        if path in {MANIFEST, SUMS} or part_path(path):
            lanes.update(("data", "catalogue"))
        elif path in {"tools/test_channel_catalog_canonical_20261118.py", "tools/build-dtt-italia.py"}:
            lanes.update(("data", "catalogue"))
        elif path.startswith("assets/warder/downloads/picons/"):
            lanes.add("data")  # SAT, terrestrial, DAB assets and provider graphics.
        elif (path.startswith(".github/warder/") or
              path.startswith(".github/workflows/") and leaf in ROUTING or
              path.startswith("docs/") or path.endswith(".md")):
            pass
        elif (path.startswith(("source/control/", "packages/", "plugin/")) or
              leaf.startswith("update") and leaf.endswith(".json") or
              leaf in {"plugin.py", "warderChannelPicons.py", "warderCanonicalPicons.py",
                       "warderPiconSync.py", "version", "version.txt"}):
            lanes.update(("skin", "radio"))  # Shared runtime, release or installer contract.
        elif re.search(r"(^|/|[-_])(?:warder)?(?:radio|dab)", lower) or "radio" in leaf.lower():
            lanes.add("radio")
        elif path.startswith(("source/", "tools/", "design/", "compatibility/")):
            lanes.add("skin")
        elif path.startswith(("assets/", ".github/workflows/")) or path.endswith(".py"):
            lanes.update(("skin", "radio"))  # Unknown executable paths never become data-only.
    return lanes


def require_manifest(raw, index):
    check(len(raw) <= 4 * 1024**2, "PiconHub catalogue exceeds the live reader limit")
    doc = json.loads(raw)
    check(doc.get("delivery") == "raw-github-parts", "Unexpected RAW catalogue transport")
    meta = {r["filename"]: r for r in doc["parts"]}
    check(len(meta) == len(doc["parts"]), "Duplicate RAW part")
    bykey = {}
    seen = set()
    for row in doc["packages"]:
        key = (row["selector_id"], row["resolution"], row["family"])
        check(key not in bykey and HEX.fullmatch(row["sha256"]), "Invalid RAW package identity")
        urls = row["parts"]
        check(urls and len(urls) <= 100, "Invalid RAW part count")
        local = [row["filename"] + ".part%02d" % i for i in range(len(urls))]
        check(not seen.intersection(local) and urls == [RAW_URL + n for n in local], "Noncanonical RAW binding")
        check(all(PART.fullmatch(n) and n in meta and HEX.fullmatch(meta[n]["sha256"])
                  and type(meta[n]["bytes"]) is int and 0 < meta[n]["bytes"] <= 20 * 1024**2 for n in local),
              "Invalid RAW part metadata")
        check(sum(meta[n]["bytes"] for n in local) == row["bytes"], "Incorrect RAW package size")
        seen.update(local)
        bykey[key] = (row, local)
    check(seen == set(meta), "Unreferenced RAW part")
    lines = index.decode("ascii").splitlines()
    entries = dict((name, digest) for digest, name in (line.split("  ", 1) for line in lines))
    expected = {n:r["sha256"] for n,r in meta.items()}
    expected["manifest.json"] = sha(raw)
    check(entries == expected and len(entries) == len(lines), "SHA256SUMS differs from the catalogue")
    return doc, meta, bykey


def show(rev, path):
    return git("show", rev + ":" + path)


def raw_view(doc):
    return {k:v for k,v in doc.items() if k not in ("builtin_release_updates", "recent_black")}


def historical_pair(base, head):
    if git("rev-parse", "--is-shallow-repository").strip() == b"true":
        git("fetch", "--quiet", "--no-tags", "--unshallow", "--filter=blob:none", "origin", base)
    target = git("ls-tree", head, "--", MANIFEST, SUMS)
    return any(git("ls-tree", rev, "--", MANIFEST, SUMS) == target
               for rev in git("log", "--first-parent", "--format=%H", base, "--", MANIFEST).decode().splitlines())


def verified_part(head, path, meta):
    leaf = path.rsplit("/", 1)[-1]
    record = git("ls-tree", head, "--", path).decode().split()
    check(len(record) == 4 and record[:2] == ["100644", "blob"] and record[3] == path, "Invalid part path " + path)
    raw = git("cat-file", "blob", record[2])
    check((len(raw), sha(raw)) == (meta[leaf]["bytes"], meta[leaf]["sha256"]), "Part SHA or size differs: " + path)
    return record[2], raw


def inventory(blob, dimensions):
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        files = archive.infolist()
        check(0 < len(files) <= 10000 and sum(x.file_size for x in files) <= 128 * 1024**2, "Unsafe ZIP inventory")
        out = {}
        for item in files:
            n = item.filename
            check(re.fullmatch(r"[A-Za-z0-9_.-]+\.png", n) and n not in out
                  and item.external_attr >> 28 != 0xA and 0 < item.file_size <= 2 * 1024**2, "Invalid PNG member " + n)
            raw = archive.read(item)  # zipfile verifies the member CRC.
            check(raw[:16] == b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" and raw[16:24] == dimensions,
                  "Invalid PNG dimensions " + n)
            out[n] = sha(raw)
        return out


def namespace(name):
    return int(name.split("_")[6], 16) >> 16


def black_locators(raw, names, chunks):
    """Project exact stored/deflated BLACK members into the existing client schema."""
    starts = []
    offset = 0
    for url, size in chunks:
        check(url.startswith(RAW_URL) and PART.fullmatch(url[len(RAW_URL):])
              and type(size) is int and 0 < size <= 20 * 1024**2, "Invalid recent RAW part")
        starts.append((url, size, offset))
        offset += size
    check(offset == len(raw), "Incorrect recent RAW archive size")
    items = {}
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        for name in sorted(names):
            entry = archive.getinfo(name)
            check(REF.fullmatch(name) and not entry.flag_bits & 1
                  and entry.compress_type in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED)
                  and 33 <= entry.file_size <= MAX_PNG and 0 < entry.compress_size <= MAX_PACKED,
                  "Unsupported recent BLACK PNG: " + name)
            png = archive.read(entry)
            check(png[:24] == struct.pack(">8sI4sII", b"\x89PNG\r\n\x1a\n", 13, b"IHDR", 220, 132),
                  "Incorrect recent BLACK PNG: " + name)
            pos = entry.header_offset
            check(raw[pos:pos+4] == b"PK\x03\x04", "Invalid recent ZIP local header")
            lo = pos + 30 + sum(struct.unpack_from("<HH", raw, pos + 26))
            hi = lo + entry.compress_size
            spans = []
            for url, size, start in starts:
                first, last = max(lo, start), min(hi, start + size)
                if first < last:
                    spans.append(dict(url=url, start=first-start, length=last-first, total=size))
            check(1 <= len(spans) <= 2 and sum(x["length"] for x in spans) == entry.compress_size,
                  "Recent BLACK member cannot be represented in two RAW ranges")
            items[name] = dict(name=name, sha256=sha(png), bytes=len(png), method=entry.compress_type, spans=spans)
    return items


def project_black(prior, fresh):
    if not fresh:
        return prior
    check(prior is None or prior.get("schema") == 1, "Unknown recent BLACK index")
    items = dict(sorted(fresh.items()))
    for old in (prior or {}).get("items", []):
        items.setdefault(old["name"], old)
    return dict(schema=1, items=list(items.values())[:RECENT_COUNT])


def recent_from_history(base, before):
    """Recover an omitted recent projection from the latest protected RAW publication."""
    if git("rev-parse", "--is-shallow-repository").strip() == b"true":
        git("fetch", "--quiet", "--no-tags", "--depth=40", "--filter=blob:none", "origin", base)
    activation = base
    for rev in git("log", "--first-parent", "-n", "40", "--format=%H", base, "--", MANIFEST).decode().splitlines():
        prior = json.loads(show(rev, MANIFEST))
        if raw_view(prior) == raw_view(before):
            activation = rev
            continue
        live = json.loads(show(activation, MANIFEST))
        check(live.get("recent_black") == before.get("recent_black") and
              live.get("builtin_release_updates") == before.get("builtin_release_updates"),
              "A newer index or Release must not be superseded by an older RAW publication")
        allowed, projected = raw_delta(rev, activation, True, project=True, repair=False)
        check(allowed and projected is not None, "Missing verified RAW publication to reindex")
        return projected.get("recent_black")
    raise ValueError("No previous RAW catalogue found on protected history")


def raw_delta(base, head, full, *, project=False, repair=True):
    paths = changed(base, head)
    files = {path for path in paths if part_path(path)}
    if not project and not files and not paths.intersection({MANIFEST, SUMS}):
        return [], None
    before_bytes, after_bytes = (show(rev, MANIFEST) for rev in (base, head))
    before, old_meta, old = require_manifest(before_bytes, show(base, SUMS))
    after, new_meta, new = require_manifest(after_bytes, show(head, SUMS))
    if raw_view(before) == raw_view(after):
        check(not files, "RAW part changes without a new catalogue binding")
        if (repair and full and before.get("builtin_release_updates") == after.get("builtin_release_updates")
                and (project or before.get("recent_black") != after.get("recent_black"))):
            expected = recent_from_history(base, before)
            check(expected is not None and (project or after.get("recent_black") == expected),
                  "Recent BLACK index differs from the verified RAW history")
            return [], dict(after, recent_black=expected)
        return [], None
    if not files:
        check(historical_pair(base, head), "Unknown RAW catalogue snapshot without new parts")
        for name in new_meta:
            path = CHANNELS + name
            check(path not in paths and git("ls-tree", base, "--", path),
                  "Historical RAW rollback requires retained parts")
        return [], None

    check({k:v for k,v in before.items() if k not in ("packages","parts","recent_black")}
          == {k:v for k,v in after.items() if k not in ("packages","parts","recent_black")}, "Mixed RAW/Release or unrelated catalogue metadata")
    check(old.keys() == new.keys(), "RAW cannot add or remove a selector slot")
    updates = {k for k in old if old[k] != new[k]}
    check(updates, "RAW metadata changed without package changes")
    check(updates == {k for k in old if k[0] in {u[0] for u in updates}}, "Incomplete selector variant matrix")
    retire = {n for k in updates for n in old[k][1]}
    add = {n for k in updates for n in new[k][1]}
    check(not add & old_meta.keys() and files == {CHANNELS + n for n in add}, "RAW parts must be new and match exactly the new bindings")
    check({n:v for n,v in old_meta.items() if n not in retire} == {n:v for n,v in new_meta.items() if n not in add},
          "Unrelated RAW part entries changed")
    for key in updates:
        a,_ = old[key]
        b,names = new[key]
        check({k:v for k,v in a.items() if k not in ("parts","bytes","filename","sha256","png_count")}
              == {k:v for k,v in b.items() if k not in ("parts","bytes","filename","sha256","png_count")},
              "RAW selector identity changed")
        check(b["sha256"] != a["sha256"] and b["filename"].endswith("-" + b["sha256"][:16] + ".zip")
              and 0 < b["bytes"] <= MAX_ZIP and all(new_meta[n]["bytes"] <= MAX_PART for n in names),
              "RAW update must use bounded content-addressed parts")
    for name in retire:
        check(CHANNELS + name not in paths, "Prior live RAW part must remain available: " + name)

    # Sparse checker fetches the named blobs in a batch rather than making one HTTP request per part.
    # The object gate has no checkout and uses the exact names returned by this verifier.
    if full:
        git("sparse-checkout", "add", "--stdin",
            data="".join("/" + CHANNELS + n + "\n" for n in sorted(add | retire)).encode())
    allowed = []
    checked = {}
    for name in sorted(add):
        path = CHANNELS + name
        check(not git("ls-tree", base, "--", path), "RAW cannot overwrite a retained file: " + name)
        obj, payload = verified_part(head, path, new_meta)
        allowed.append((obj, path))
        if full:
            checked[name] = payload
    if not full:
        return allowed, None

    def contents(row, names, current):
        chunks = [checked[n] if current else Path(CHANNELS + n).read_bytes() for n in names]
        meta = new_meta if current else old_meta
        check(all((len(b), sha(b)) == (meta[n]["bytes"], meta[n]["sha256"]) for n,b in zip(names, chunks)),
              "Incorrect raw part SHA-256 or size")
        raw = b"".join(chunks)
        check((len(raw), sha(raw)) == (row["bytes"], row["sha256"]), "Incorrect archive SHA-256 or size")
        result = inventory(raw, struct.pack(">II", *map(int, row["resolution"].split("x"))))
        check(row["png_count"] == len(result), "Incorrect PNG count")
        return result, raw

    preserved = added = 0
    by_selector = {}
    locators = {}
    overridden = {(r["selector_id"],r["resolution"],r["family"])
                  for r in before.get("builtin_release_updates", {}).get("packages", [])}
    overridden.update((r["selector_id"],r["resolution"],r["family"])
                      for r in before.get("release_assets", {}).get("packages", []))
    for key in sorted(updates):
        a, pa = old[key]
        b, pb = new[key]
        previous, _ = contents(a, pa, False)
        candidate, raw = contents(b, pb, True)
        check(all(candidate.get(n) == h for n,h in previous.items()), "RAW cannot replace or remove existing approved PNGs")
        fresh = candidate.keys() - previous.keys()
        check(fresh and all(REF.fullmatch(n) for n in fresh), "RAW requires valid new service references")
        # A RAW addition cannot silently move an unrelated service into this package.
        existing_namespaces = {namespace(n) for n in previous if REF.fullmatch(n)}
        check(all(namespace(n) in existing_namespaces for n in fresh),
              "New service namespace does not belong to this approved selector")
        expected = by_selector.setdefault(key[0], fresh)
        check(expected == fresh, "Inconsistent added references across selector variants")
        preserved += len(previous)
        added += len(fresh)
        if key[1:] == BLACK and key not in overridden:
            chunks = [(url, new_meta[n]["bytes"]) for url, n in zip(b["parts"], pb)]
            for name, item in black_locators(raw, fresh, chunks).items():
                locators.setdefault(name, item)
    expected = project_black(before.get("recent_black"), locators)
    check(project or after.get("recent_black") == expected, "Recent BLACK index differs from the verified RAW delta")
    if expected is not None:
        after = dict(after, recent_black=expected)
    print(f"Verified RAW: {len(updates)} ZIPs, {preserved} original PNGs byte-identical, {added} added; SHA-256 and CRC PASS")
    return allowed, after


def test_scope():
    cases = (
        ([MANIFEST, SUMS], {"data","catalogue"}),
        ([CHANNELS + "warder-dtt-italia-example.zip.part00"], {"data","catalogue"}),
        (["assets/warder/downloads/picons/providers/black/demo.png"], {"data"}),
        (["assets/warder/downloads/picons/satellites/dab/example.png"], {"data"}),
        (["source/package-root/usr/lib/enigma2/python/Plugins/Extensions/setupGlass17/warderRadioLive.py"], {"radio"}),
        (["source/package-root/usr/share/enigma2/hd_glass17/skin.xml"], {"skin"}),
        ([MANIFEST, "source/skin.xml", "tools/test-radio-world.py"], {"data","catalogue","skin","radio"}),
        ([MANIFEST, "packages/test.ipk"], {"data","catalogue","skin","radio"}),
        ([".github/workflows/verify-radio-release.yml", ".github/warder/picon-ci.py"], set()),
        ([MANIFEST, ".github/workflows/warder-approved-scope-auto-merge.yml"], {"data","catalogue"}),
        ([".github/workflows/unknown-publisher.yml"], {"skin","radio"}),
    )
    for paths, result in cases:
        check(classify(paths) == result, "Invalid change scope for " + repr(paths))
    print(f"Change scope: {len(cases)} routing cases PASS")


def test_recent():
    old = {"schema": 1, "items": [{"name": str(i)} for i in range(6)]}
    aliases = {n:{"name": n, "sha256": "a" * 64} for n in ("B","A")}
    projected = project_black(old, aliases)
    check([x["name"] for x in projected["items"]] == ["A","B","0","1","2","3"],
          "Recent BLACK must retain both reference aliases and exactly six entries")
    check(project_black(old, {}) == old, "Unrelated data unexpectedly changed recent BLACK")
    promoted = project_black(projected, {"2":{"name":"2"}})
    check([x["name"] for x in promoted["items"]] == ["2","A","B","0","1","3"],
          "Recent BLACK must deduplicate repeated names and preserve relative order")
    print("Recent BLACK projection: order, six entries and alias handling PASS")


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("scope","object-gate","catalogue","project-recent","retirement-state","selftest"))
    parser.add_argument("--base")
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--output", type=Path)
    options = parser.parse_args()
    if options.mode == "selftest":
        test_scope()
        test_recent()
        return
    if options.mode == "retirement-state":
        check(fully_retired_state(options.head) or retired_state(options.head),
              "No verified retirement at this revision")
        return
    check(options.base and re.fullmatch(r"[0-9a-f]{40}", options.base) and options.base != "0"*40,
          "Missing trusted catalogue or scope base")
    if options.mode == "scope":
        found = classify(changed(options.base, options.head))
        for lane in ("data","catalogue","skin","radio"):
            print(f"{lane}={'true' if lane in found else 'false'}")
    elif options.mode == "object-gate":
        allowed = retirement_transition(options.base, options.head)
        if allowed is None:
            allowed, _ = raw_delta(options.base, options.head, False)
        options.output.write_text("".join(f"{h} {p}\n" for h,p in allowed), encoding="ascii")
    elif options.mode == "catalogue":
        retired = retirement_transition(options.base, options.head)
        if retired is not None:
            print("retirement_verified=true")
            return
        _, projected = raw_delta(options.base, options.head, True)
        print("raw_verified=" + ("true" if projected is not None else "false"))
    else:
        _, projected = raw_delta(options.base, options.head, True, project=True)
        check(projected is not None and options.output, "No verified RAW projection or output directory")
        options.output.mkdir(parents=True, exist_ok=True)
        payload = (json.dumps(projected, ensure_ascii=False, indent=2) + "\n").encode()
        check(len(payload) <= 4 * 1024**2, "Projected catalogue exceeds the live reader limit")
        (options.output / "manifest.json").write_bytes(payload)
        index = [sha(payload) + "  manifest.json"] + [p["sha256"] + "  " + p["filename"] for p in projected["parts"]]
        (options.output / "SHA256SUMS").write_text("\n".join(index) + "\n", encoding="ascii")


if __name__ == "__main__":
    run()
