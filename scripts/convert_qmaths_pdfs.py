#!/usr/bin/env python3
"""Convert QMaths RRB NTPC UG English PDFs to Markdown for easy access.

Usage (once the PDF files are in the workspace):

    python3 -m venv .venv && .venv/bin/pip install pypdf
    .venv/bin/python scripts/convert_qmaths_pdfs.py path/to/FILE.pdf [more.pdf ...]

For each PDF this writes, next to the PDF (or in --out dir):
  * <name>.raw.md      - full extracted text, page-marked, untouched
  * <name>.questions.md- questions split out at "Q<n> Quant/Reasoning/GA"
                        headings, one block per question

Notes for the human/LLM clean-up pass that follows:
  * The correct option is highlighted (green tick) in the PDF. Text
    extraction may place the tick on its own line; verify keyed answers
    against the page images for image-based questions.
  * Image-based questions (figures, DI charts, Venn/paper-folding items)
    have little or no text per page. The raw file marks every page, so
    those pages can be rendered to images and transcribed visually.
  * QMaths compilations restart numbering at Q1 for every shift/set.
    Blocks are therefore labelled PDF-page + running index, not just Q<n>.

This script only needs pypdf (PyPI is reachable from the sandbox).
"""
import argparse
import pathlib
import re
import sys

try:
    from pypdf import PdfReader
except ImportError:
    sys.exit("pypdf not installed. Run: pip install pypdf")

QHEAD = re.compile(r"\bQ\s?(\d{1,3})\s+(Quant|Reasoning|GA)\b")


def extract(pdf: pathlib.Path):
    reader = PdfReader(str(pdf))
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception as exc:  # keep going; flag the page
            text = f"[EXTRACTION ERROR: {exc}]"
        pages.append((i, text))
    return pages


def write_raw(pdf: pathlib.Path, pages, outdir: pathlib.Path):
    out = outdir / f"{pdf.stem}.raw.md"
    lines = [f"# {pdf.name} — raw extracted text", ""]
    for pageno, text in pages:
        lines.append(f"\n---\n\n## Page {pageno}\n")
        lines.append(text.strip() or "[no text on this page — likely image-based]")
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


def write_questions(pdf: pathlib.Path, pages, outdir: pathlib.Path):
    out = outdir / f"{pdf.stem}.questions.md"
    full = "\n".join(text for _, text in pages)
    hits = list(QHEAD.finditer(full))
    lines = [
        f"# {pdf.name} — questions (auto-split)",
        "",
        f"{len(hits)} question headings detected. Numbering restarts per shift.",
        "",
    ]
    for idx, hit in enumerate(hits):
        start = hit.start()
        end = hits[idx + 1].start() if idx + 1 < len(hits) else len(full)
        block = full[start:end].strip()
        lines.append(f"\n### Block {idx + 1}: Q{hit.group(1)} {hit.group(2)}\n")
        lines.append("```text")
        lines.append(block[:4000])  # cap runaway blocks; raw file has all
        lines.append("```")
    out.write_text("\n".join(lines), encoding="utf-8")
    return out, len(hits)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pdfs", nargs="+", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path, default=None,
                    help="output directory (default: each PDF's folder)")
    args = ap.parse_args()
    for pdf in args.pdfs:
        if not pdf.exists():
            print(f"MISSING: {pdf}")
            continue
        outdir = args.out or pdf.parent
        outdir.mkdir(parents=True, exist_ok=True)
        pages = extract(pdf)
        raw = write_raw(pdf, pages, outdir)
        qfile, n = write_questions(pdf, pages, outdir)
        empty = sum(1 for _, t in pages if not t.strip())
        print(f"{pdf.name}: {len(pages)} pages "
              f"({empty} text-empty/image pages) -> {raw.name}, "
              f"{qfile.name} ({n} question headings)")


if __name__ == "__main__":
    main()
