"""Standard-library verification for the depolarizing-capacity research handoff."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo

ROOT = Path(__file__).resolve().parent
EARLY = ROOT / "01-origins"
OLD = EARLY / "Tight_mn_Codex"


def ensure(condition, message):
    if not condition:
        raise ValueError(str(message))


def load_manifest(path):
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        h, name = line.split("  ", 1)
        ensure(len(h) == 64 and name not in rows, name)
        rel = Path(name)
        ensure(not rel.is_absolute() and ".." not in rel.parts, name)
        rows[name] = h
    return rows


def check_manifest(path):
    rows = load_manifest(path)
    for name, h in rows.items():
        p = path.parent / name
        ensure(sha256(p.read_bytes()).hexdigest() == h, p)
    print("Files checked:", len(rows), path.relative_to(ROOT), flush=True)
    return rows


def history(rebuild=False):
    """The original 844-member ZIP is redundant with the checked source tree."""
    rows = check_manifest(OLD / "SHA256SUMS")
    handoff = load_manifest(EARLY / "HANDOFF_SHA256SUMS")
    originals = [k for k in handoff if k.startswith("original/")]
    ensure(len(originals) == 1 and len(rows) == 843, "unexpected early inventory")
    target = originals[0]
    for name, h in handoff.items():
        if name == target:
            continue
        p = EARLY / name
        ensure(sha256(p.read_bytes()).hexdigest() == h, p)
    print("Early handoff entries checked:", len(handoff)-1, flush=True)
    if not rebuild:
        return
    # Recreate the 2026-12-12 restored copy. Different zlib versions may
    # encode the same uncompressed data differently. Never overwrite a file.
    buf = BytesIO()
    names = sorted(list(rows) + ["SHA256SUMS"])
    with ZipFile(buf, "w", compression=ZIP_DEFLATED, compresslevel=7) as archive:
        for name in names:
            item = ZipInfo("Tight_mn_Codex/" + name, (2026, 12, 12, 16, 1, 10))
            item.create_system = 3
            item.external_attr = 0o600 << 16
            archive.writestr(item, (OLD / name).read_bytes(),
                             compress_type=ZIP_DEFLATED, compresslevel=7)
    data = buf.getvalue()
    with ZipFile(BytesIO(data)) as z:
        ensure(len(z.infolist()) == 844, "restored count")
        for name in z.namelist():
            ensure(z.read(name) == (EARLY / name).read_bytes(), name)
    digest = sha256(data).hexdigest()
    print("Restored container SHA-256:", digest)
    ensure(digest == handoff[target], "ZIP bytes differ. Check zlib version. Files passed individually.")
    out = EARLY / target
    out.parent.mkdir(exist_ok=True)
    if out.exists():
        ensure(out.read_bytes() == data, "existing ZIP differs, refusing overwrite")
    else:
        with out.open("xb") as f:
            f.write(data)
    print("Verified restored file:", out.relative_to(ROOT))


def nested():
    for outer, inner in [("04-double-bkt", "03-endpoints"), ("03-endpoints", "02-hashing")]:
        with ZipFile(ROOT / outer / "previous.zip") as z:
            for item in z.infolist():
                if not item.is_dir():
                    ensure(z.read(item) == (ROOT / inner / item.filename).read_bytes(), item.filename)
            print(outer, "archive matches", inner, len(z.infolist()), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="rerun all standard-library certificates")
    parser.add_argument("--restore", action="store_true", help="also rebuild the redundant 844-entry historical ZIP")
    args = parser.parse_args()
    ensure(__debug__, "run Python without -O")
    check_manifest(ROOT / "SOURCES.sha256")
    history(args.restore)
    nested()
    for folder in ("02-hashing/history", "02-hashing", "04-double-bkt", "05-bounds"):
        check_manifest(ROOT / folder / "SHA256SUMS")
    if args.full:
        for folder, name in [
            ("01-origins/Tight_mn_Codex", "verification/verify_integrity.py"),
            ("02-hashing/history", "verify_all.py"),
            ("02-hashing", "verify_all.py"),
            ("03-endpoints", "verify_all.py"),
            ("04-double-bkt", "verify_all.py"),
            ("05-bounds", "verify_curve.py"),
        ]:
            print("Testing", folder, name, flush=True)
            subprocess.run([sys.executable, "-B", name], cwd=ROOT / folder, check=True)
    print("Requested checks passed. They do not certify arbitrary block lengths.")


if __name__ == "__main__":
    main()
