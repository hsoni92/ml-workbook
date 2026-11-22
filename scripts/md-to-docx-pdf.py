"""Convert a markdown file to .docx (pandoc via pypandoc_binary) and optionally .pdf (LibreOffice).

Usage (from scripts/):
    uv run md-to-docx-pdf.py path/to/answers.md [--pdf] [--out-dir DIR] [--name BASENAME]

The docx is built by pandoc, so tables, code blocks and $...$ math are kept.
The pdf is built by pandoc + pdflatex (needs pdflatex on PATH), because LibreOffice here has no Math
component and drops equations from the docx. Rupee sign is mapped to "Rs" in the PDF. Use --pdf-via-soffice
only for documents without math.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import pypandoc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("md")
    ap.add_argument("--pdf", action="store_true", help="also produce a PDF via LibreOffice")
    ap.add_argument("--out-dir", help="default: same folder as the markdown file")
    ap.add_argument("--name", help="output base name without extension (default: markdown file stem)")
    ap.add_argument("--pdf-via-soffice", action="store_true", help="make the pdf from the docx with LibreOffice (math is lost)")
    ap.add_argument("--reference-doc", help="optional pandoc reference .docx for styles")
    args = ap.parse_args()

    src = Path(args.md).resolve()
    out_dir = Path(args.out_dir).resolve() if args.out_dir else src.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    base = args.name or src.stem
    docx = out_dir / f"{base}.docx"

    extra = ["--from=markdown+pipe_tables+tex_math_dollars", "--wrap=none"]
    if args.reference_doc:
        extra.append(f"--reference-doc={args.reference_doc}")
    extra.append(f"--resource-path={src.parent}")
    pypandoc.convert_file(str(src), "docx", outputfile=str(docx), extra_args=extra)
    print(f"wrote {docx}")

    if args.pdf and not args.pdf_via_soffice:
        pdf = out_dir / f"{base}.pdf"
        hdr = out_dir / ".pdf-header.tex"
        hdr.write_text("\\usepackage{amsmath,amssymb}\n\\DeclareUnicodeCharacter{20B9}{Rs\\,}\n")
        try:
            pypandoc.convert_file(str(src), "pdf", outputfile=str(pdf), extra_args=extra + [
                "--pdf-engine=pdflatex", f"--include-in-header={hdr}", "-V", "geometry:margin=2.2cm", "-V", "fontsize=11pt"])
        finally:
            hdr.unlink(missing_ok=True)
        print(f"wrote {pdf}")
    elif args.pdf:
        soffice = shutil.which("soffice") or shutil.which("libreoffice")
        if not soffice:
            sys.exit("LibreOffice (soffice) not found; cannot make PDF")
        subprocess.run(
            [soffice, "--headless", "--convert-to", "pdf", "--outdir", str(out_dir), str(docx)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        print(f"wrote {out_dir / (base + '.pdf')}")


if __name__ == "__main__":
    main()
