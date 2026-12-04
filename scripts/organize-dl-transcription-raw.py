#!/usr/bin/env python3
"""Organize Deep Learning Lumen raw zips + class-note PDFs into transcriptions/week-NN."""

from __future__ import annotations

import io
import re
import subprocess
import tempfile
import zipfile
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dl_class_notes_md import format_class_notes

RAW = Path(
    "bits-pilani/trimester-4/notes/deep-learning/transcriptions/raw"
).resolve()
OUT_ROOT = RAW.parent

MODULE_RE = re.compile(r"^M(\d+)_L(\d+)_V(\d+)_(.+)_Transcript\.pdf$", re.IGNORECASE)
def slugify(name: str) -> str:
    name = re.sub(r"\.pdf$", "", name, flags=re.IGNORECASE)
    name = re.sub(r"_Transcript$", "", name, flags=re.IGNORECASE)
    name = name.replace("_", "-").lower()
    name = re.sub(r"[^a-z0-9-]+", "-", name)
    return re.sub(r"-+", "-", name).strip("-")


def pdf_to_text(pdf_path: Path) -> str:
    result = subprocess.run(
        ["pdftotext", "-layout", str(pdf_path), "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.replace("\f", "\n\n").strip()


def pdf_to_markdown(pdf_path: Path, module_num: int) -> str:
    return format_class_notes(pdf_to_text(pdf_path), module_num=module_num)


def transcript_sort_key(name: str) -> tuple[int, int, int, str]:
    m = MODULE_RE.match(name)
    if m:
        return (int(m.group(1)), int(m.group(2)), int(m.group(3)), name)
    return (999, 999, 999, name)


def transcript_pdfs_from_week_zip(zip_path: Path) -> list[tuple[str, bytes]]:
    """Return (filename, pdf_bytes) for all transcript PDFs in a week archive."""
    found: list[tuple[str, bytes]] = []

    def collect(zf: zipfile.ZipFile, prefix: str = "") -> None:
        for info in zf.infolist():
            name = info.filename
            if name.endswith("/"):
                continue
            base = Path(name).name
            if base.lower().endswith("_transcript.pdf"):
                found.append((base, zf.read(info)))
            elif base == "Week 8.zip" and zip_path.name == "Week 8.zip":
                inner = zf.read(info)
                with zipfile.ZipFile(io.BytesIO(inner)) as inner_zf:
                    collect(inner_zf)

    with zipfile.ZipFile(zip_path) as zf:
        collect(zf)

    found.sort(key=lambda pair: transcript_sort_key(pair[0]))
    return found


def main() -> None:
    if not RAW.is_dir():
        raise SystemExit(f"missing raw dir: {RAW}")

    for week in range(1, 14):
        week_slug = f"week-{week:02d}"
        dest = OUT_ROOT / week_slug
        dest.mkdir(parents=True, exist_ok=True)

        zip_path = RAW / f"Week {week}.zip"
        if zip_path.is_file():
            pdfs = transcript_pdfs_from_week_zip(zip_path)
            for i, (fname, data) in enumerate(pdfs, start=1):
                stem = slugify(fname)
                if not stem.endswith("-transcript"):
                    stem += "-transcript"
                with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
                    tmp.write(data)
                    tmp_path = Path(tmp.name)
                try:
                    text = pdf_to_text(tmp_path)
                    (dest / f"{i:02d}-{stem}.txt").write_text(text + "\n", encoding="utf-8")
                finally:
                    tmp_path.unlink(missing_ok=True)
            print(f"{week_slug}: {len(pdfs)} transcript(s)")

        notes_pdf = RAW / f"Deep_Learning_Module{week}_Class_Notes.pdf"
        if notes_pdf.is_file():
            md = pdf_to_markdown(notes_pdf, week)
            (dest / f"00-module-{week:02d}-class-notes.md").write_text(md, encoding="utf-8")
            print(f"{week_slug}: class notes md")

    print(f"Done -> {OUT_ROOT}")


if __name__ == "__main__":
    main()
