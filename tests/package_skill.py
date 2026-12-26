"""Build a deterministic skill ZIP and checksums in a separate output directory."""
import argparse
import hashlib
import io
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_STORED

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "breakout"
VERSION = "v0.1.0-alpha.1"
# Date maintenance builds so the original Alpha 01 downloads stay intact.
BUILD = "breakout-skill-20261226"
ZIP_NAME = BUILD + ".zip"
CHECKSUM_NAME = BUILD + ".sha256"
FILES = ("SKILL.md", "agents/openai.yaml", "assets/icon.svg",
         "references/external-review.md", "references/independent-review.md")


def build():
    """Include only the public payload. Use fixed metadata, LF and no compressor."""
    payload = {"LICENSE": ROOT / "LICENSE"}
    payload.update({"breakout/" + name: SKILL / name for name in FILES})
    result = io.BytesIO()
    with ZipFile(result, "w", compression=ZIP_STORED) as out:
        for name, file in payload.items():
            if file.resolve() != file or not file.is_file():
                raise ValueError(f"Expected an ordinary file: {name}")
            item = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            out.writestr(item, file.read_text(encoding="utf-8").encode("utf-8"))
    return result.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Empty directory outside this checkout")
    dest = parser.parse_args().output.resolve()
    if dest.is_relative_to(ROOT) or (dest.exists() and (not dest.is_dir() or any(dest.iterdir()))):
        parser.error("Choose an empty directory outside the checkout.")
    data = build()
    digest = hashlib.sha256(data).hexdigest()
    dest.mkdir(parents=True, exist_ok=True)
    with (dest / ZIP_NAME).open("xb") as out:
        out.write(data)
    with (dest / CHECKSUM_NAME).open("xb") as out:
        out.write(f"{digest}  {ZIP_NAME}\n".encode("ascii"))
    print(f"{digest}  {ZIP_NAME} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
