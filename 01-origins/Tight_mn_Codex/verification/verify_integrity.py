"""Verify archived files, source hashes and byte-exact dimension-reduction inputs.

Run from any working directory. Does not import or run archived project scripts.
"""
import csv
import hashlib
import sys
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent.parent


def sha256(path):
    with path.open("rb") as source:
        digest = hashlib.sha256()
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify():
    manifest = ROOT / "SHA256SUMS"
    verified = {}
    for line in manifest.read_text(encoding="utf8").splitlines():
        digest, name = line.split("  ", 1)
        rel = PurePosixPath(name)
        if rel.is_absolute() or ".." in rel.parts or name in verified:
            raise ValueError("unsafe or duplicate entry: " + name)
        if len(digest) != 64 or sha256(ROOT / name) != digest:
            raise ValueError("checksum failed: " + name)
        verified[name] = digest
    with (ROOT / "sources/SOURCE_MAP.tsv").open(encoding="utf8", newline="") as f:
        sources = list(csv.DictReader(f, delimiter="\t"))
    for row in sources:
        if verified.get(row["path_in_this_package"]) != row["sha256"]:
            raise ValueError("source mapping failed: " + row["path_in_this_package"])

    inputs = ROOT / "dimension_reduction"
    with ZipFile(inputs / "Dimension_reduction(1).zip") as archive:
        if archive.testzip() is not None or len(archive.namelist()) != 27:
            raise ValueError("original dimension-reduction archive failed")
        for member in archive.infolist():
            if (inputs / "original" / member.filename).read_bytes() != archive.read(member):
                raise ValueError("original input differs: " + member.filename)
    report_dir = ROOT / "sources/early/evidence/reports"
    early = {int(p.stem[5:]) for p in report_dir.glob("round*")}
    if early != set(range(1, 36)) - {24}:
        raise ValueError("early report index differs from documented coverage")
    for n in range(36, 55):
        if not (ROOT / f"sources/rounds/R{n}.pdf").is_file():
            raise ValueError(f"missing late primary R{n}")
    print(f"OK: {len(verified)} files, {len(sources)} source records, 27 original inputs, "
          f"{len(early)} early and 19 later primary reports.")


if __name__ == "__main__":
    try:
        verify()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
