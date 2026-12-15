"""
ATS Resume Exporter: Converts authored Markdown resumes in resumes/*_ATS.md
into clean, single-column ATS-parseable DOCX and PDF binaries.
"""

import glob
import os
import re
from xml.sax.saxutils import escape

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer


NAVY = HexColor("#1B365D")
DARK = HexColor("#1E293B")
MUTED = HexColor("#475569")
RULE_COLOR = HexColor("#CBD5E1")

DOCX_NAVY = RGBColor(0x1B, 0x36, 0x5D)
DOCX_DARK = RGBColor(0x1E, 0x29, 0x3B)
DOCX_MUTED = RGBColor(0x47, 0x55, 0x69)


def strip_md_links(text: str) -> str:
    """Convert markdown links [label](url) into clean ATS-safe text."""
    return re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", text)


def md_inline_to_reportlab(text: str) -> str:
    """Convert inline markdown links, bold, and code into ReportLab XML markup safely."""
    pattern = r"(\[[^\]]+\]\(https?://[^)]+\)|\*\*[^*]+\*\*|`[^`]+`)"
    parts = re.split(pattern, text)
    out = []
    for part in parts:
        if not part:
            continue
        link_m = re.fullmatch(r"\[([^\]]+)\]\((https?://[^)]+)\)", part)
        if link_m:
            out.append(f'<a href="{escape(link_m.group(2))}" color="#1B365D">{escape(link_m.group(1))}</a>')
        elif part.startswith("**") and part.endswith("**"):
            inner = part[2:-2].replace("`", "")
            out.append(f"<b>{escape(inner)}</b>")
        elif part.startswith("`") and part.endswith("`"):
            out.append(escape(part[1:-1]))
        else:
            out.append(escape(part.replace("`", "")))
    return "".join(out)


def add_bottom_border(paragraph) -> None:
    """Add thin bottom border under section headings in Word DOCX."""
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), "1B365D")
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def add_docx_formatted_runs(paragraph, text: str, base_size: float = 9.0, base_color=DOCX_DARK) -> None:
    """Render bold and code inline markdown tokens cleanly in python-docx."""
    clean = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", text)
    parts = re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", clean)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2].replace("`", ""))
            run.bold = True
        elif part.startswith("`") and part.endswith("`"):
            run = paragraph.add_run(part[1:-1])
        else:
            run = paragraph.add_run(part.replace("`", ""))
        run.font.name = "Calibri"
        run.font.size = Pt(base_size)
        run.font.color.rgb = base_color


def parse_resume_lines(md_path: str) -> list[str]:
    with open(md_path, "r", encoding="utf-8") as f:
        return [line.rstrip() for line in f]


def export_pdf(lines: list[str], pdf_path: str) -> None:
    """Render clean single-column 1-page ATS PDF."""
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=LETTER,
        leftMargin=0.42 * inch,
        rightMargin=0.42 * inch,
        topMargin=0.33 * inch,
        bottomMargin=0.32 * inch,
    )
    styles = getSampleStyleSheet()
    name_style = ParagraphStyle(
        "NameStyle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=14.2,
        leading=16,
        textColor=NAVY,
        spaceAfter=1,
        alignment=TA_LEFT,
    )
    sub_style = ParagraphStyle(
        "SubStyle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=10.5,
        textColor=DARK,
        spaceAfter=1,
    )
    meta_style = ParagraphStyle(
        "MetaStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.0,
        leading=10.0,
        textColor=MUTED,
        spaceAfter=1.2,
    )
    h2_style = ParagraphStyle(
        "H2Style",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.2,
        leading=11.0,
        textColor=NAVY,
        spaceBefore=4.5,
        spaceAfter=1.5,
        keepWithNext=True,
    )
    h3_style = ParagraphStyle(
        "H3Style",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=10.2,
        textColor=DARK,
        spaceBefore=2.5,
        spaceAfter=0.5,
        keepWithNext=True,
    )
    italic_meta_style = ParagraphStyle(
        "ItalicMeta",
        parent=styles["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=7.8,
        leading=9.6,
        textColor=MUTED,
        spaceAfter=1.2,
        keepWithNext=True,
    )
    body_style = ParagraphStyle(
        "BodyStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.0,
        leading=10.0,
        textColor=DARK,
        spaceAfter=1.5,
    )
    bullet_style = ParagraphStyle(
        "BulletStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.9,
        leading=9.85,
        textColor=DARK,
        leftIndent=10,
        firstLineIndent=-7,
        spaceAfter=1.3,
    )

    story = []
    header_idx = 0
    for raw in lines:
        s = raw.strip()
        if not s:
            continue
        if s == "---":
            story.append(Spacer(1, 1))
            story.append(HRFlowable(width="100%", thickness=0.5, color=RULE_COLOR, spaceBefore=0.5, spaceAfter=2))
            continue
        if s.startswith("# "):
            story.append(Paragraph(escape(s[2:].strip()), name_style))
            header_idx = 1
            continue
        if s.startswith("## "):
            story.append(Paragraph(escape(s[3:].strip()), h2_style))
            story.append(HRFlowable(width="100%", thickness=0.65, color=NAVY, spaceBefore=0, spaceAfter=2))
            continue
        if s.startswith("### "):
            story.append(Paragraph(escape(s[4:].strip()), h3_style))
            continue
        if s.startswith("*") and s.endswith("*") and not s.startswith("**"):
            story.append(Paragraph(escape(s.strip("*")), italic_meta_style))
            continue
        if s.startswith("- "):
            story.append(Paragraph("•  " + md_inline_to_reportlab(s[2:].strip()), bullet_style))
            continue
        if header_idx == 1 and s.startswith("**"):
            story.append(Paragraph(md_inline_to_reportlab(s), sub_style))
            header_idx = 2
            continue
        if header_idx in (1, 2) and ("@" in s or "linkedin.com" in s or "Availability:" in s):
            story.append(Paragraph(md_inline_to_reportlab(s), meta_style))
            continue
        story.append(Paragraph(md_inline_to_reportlab(s), body_style))

    doc.build(story)


def export_docx(lines: list[str], docx_path: str) -> None:
    """Render clean single-column 1-page-fit ATS DOCX."""
    doc = Document()
    for sec in doc.sections:
        sec.page_width = Inches(8.5)
        sec.page_height = Inches(11.0)
        sec.top_margin = Inches(0.35)
        sec.bottom_margin = Inches(0.32)
        sec.left_margin = Inches(0.44)
        sec.right_margin = Inches(0.44)

    for raw in lines:
        s = raw.strip()
        if not s or s == "---":
            continue
        if s.startswith("# "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(1.5)
            r = p.add_run(s[2:].strip())
            r.bold = True
            r.font.name = "Calibri"
            r.font.size = Pt(14.5)
            r.font.color.rgb = DOCX_NAVY
            continue
        if s.startswith("## "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(s[3:].strip())
            r.bold = True
            r.font.name = "Calibri"
            r.font.size = Pt(9.8)
            r.font.color.rgb = DOCX_NAVY
            add_bottom_border(p)
            continue
        if s.startswith("### "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(0.5)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(s[4:].strip())
            r.bold = True
            r.font.name = "Calibri"
            r.font.size = Pt(9.0)
            r.font.color.rgb = DOCX_DARK
            continue
        if s.startswith("*") and s.endswith("*") and not s.startswith("**"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(1.5)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(s.strip("*"))
            r.italic = True
            r.font.name = "Calibri"
            r.font.size = Pt(8.2)
            r.font.color.rgb = DOCX_MUTED
            continue
        if s.startswith("- "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.16)
            p.paragraph_format.first_line_indent = Inches(-0.11)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(1.2)
            r = p.add_run("• ")
            r.font.name = "Calibri"
            r.font.size = Pt(8.5)
            r.font.color.rgb = DOCX_DARK
            add_docx_formatted_runs(p, s[2:].strip(), 8.4, DOCX_DARK)
            continue

        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1.5)
        is_meta = ("@" in s or "linkedin.com" in s or "Availability:" in s)
        clean_s = strip_md_links(s) if is_meta else s
        add_docx_formatted_runs(p, clean_s, 8.3 if is_meta else 8.5, DOCX_MUTED if is_meta else DOCX_DARK)

    doc.save(docx_path)


def main() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    md_files = sorted(glob.glob(os.path.join(base_dir, "*_ATS.md")))
    if not md_files:
        print(f"No *_ATS.md files found in {base_dir}")
        return
    for md in md_files:
        stem = os.path.splitext(md)[0]
        lines = parse_resume_lines(md)
        pdf_out = stem + ".pdf"
        docx_out = stem + ".docx"
        export_pdf(lines, pdf_out)
        export_docx(lines, docx_out)
        print(f"Exported: {os.path.basename(pdf_out)} & {os.path.basename(docx_out)}")


if __name__ == "__main__":
    main()
