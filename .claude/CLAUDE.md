# Repo notes for Claude

## Assignment submissions
- Follow `.cursor/skills/university-assignment-submission/SKILL.md` (student voice, no emojis, no AI-sounding text). Student identity and file naming: `2025EM1100506_Himanshu_Soni_<Course>_<Assignment>.<ext>`.
- Write answers as markdown first, then convert. Do not hand-write HTML and convert it with soffice.

## Conversion tooling (already set up)
- `scripts/md-to-docx-pdf.py` converts markdown to .docx using pandoc (bundled through `pypandoc_binary` in `scripts/pyproject.toml`, so no system pandoc is needed). The .pdf is built by pandoc + `pdflatex`, because LibreOffice here has no Math component and drops equations from the docx. The rupee sign becomes "Rs" in the PDF. Images are resolved relative to the markdown file. `--pdf-via-soffice` is available for documents without math.
- Excel assignments: openpyxl cannot create PivotTables. Drive LibreOffice through UNO instead (`python3` with `import uno`, `soffice --headless --accept=socket,...`) and save with the "Calc MS Excel 2007 XML" filter. Use `$'Sheet Name'.A1` references and `;` separators when calling setFormula.
- Run from the repo root:
  `make md-convert FILE=<path>.md NAME=<output base name> PDF=1 [OUT=<dir>]`
  or directly: `cd scripts && uv run md-to-docx-pdf.py <abs path to .md> --pdf --name <base>`
- Tables use pipe syntax, math uses `$...$`, code uses fenced blocks.
- After converting, render a page to check it (`pdftoppm -r 50 -png -f 1 -l 1 file.pdf /tmp/pg`) and look at it.
- Other tools: `make notes-pdf` (notes to PDF via playwright), `make mermaid-validate`, `make encrypt` / `make decrypt` (vault; plain files get encrypted as `.enc` on commit).
