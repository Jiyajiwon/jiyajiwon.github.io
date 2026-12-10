#!/usr/bin/env python3
"""Build the 2-page academic PDF from _data/cv.yml.

Usage (at repository root):
    python3 -m pip install reportlab pyyaml
    python3 _scripts/build_research_cv.py

The PDF complements the Jekyll CV page. No server or RenderCV installation needed.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape

import yaml
from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/rendercv/rendercv_output/Jiwon_Ryu_CV.pdf"
CV = yaml.safe_load((ROOT / "_data/cv.yml").read_text(encoding="utf-8"))["cv"]

# The site requests Palatino Linotype in CSS. For the downloadable PDF,
# use a locally installed Palatino when available; otherwise embed the
# open-licensed, Palatino-style TeX Gyre Pagella. No font files are distributed.
FONT_PAIRS = [
    ("/System/Library/Fonts/Supplemental/Palatino.ttf", "/System/Library/Fonts/Supplemental/Palatino Bold.ttf"),
    ("/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"),
]
REGULAR, BOLD = "Times-Roman", "Times-Bold"
font_dir = Path('/usr/share/fonts/X11/Type1')
if (font_dir / 'qplr.pfb').exists():
    from reportlab.pdfbase.pdfmetrics import EmbeddedType1Face, Font
    for font_name, filename in (("Pagella", "qplr"), ("Pagella-Bold", "qplb"), ("Pagella-Italic", "qplri"), ("Pagella-BoldItalic", "qplbi")):
        face = EmbeddedType1Face(str(font_dir / (filename + '.afm')), str(font_dir / (filename + '.pfb')))
        pdfmetrics.registerTypeFace(face)
        pdfmetrics.registerFont(Font(font_name, face.name, 'WinAnsiEncoding'))
    pdfmetrics.registerFontFamily('Pagella', normal='Pagella', bold='Pagella-Bold', italic='Pagella-Italic', boldItalic='Pagella-BoldItalic')
    REGULAR, BOLD = 'Pagella', 'Pagella-Bold'
else:
    for regular_path, bold_path in FONT_PAIRS:
        if Path(regular_path).exists() and Path(bold_path).exists():
            pdfmetrics.registerFont(TTFont("ResearchRegular", regular_path))
            pdfmetrics.registerFont(TTFont("ResearchBold", bold_path))
            pdfmetrics.registerFontFamily("ResearchRegular", normal="ResearchRegular", bold="ResearchBold")
            REGULAR, BOLD = "ResearchRegular", "ResearchBold"
            break

INK, MUTED, GREEN, LINE = (
    colors.HexColor(x) for x in ("#242723", "#626963", "#354e61", "#c7c9c0")
)
ST = {
    "name": ParagraphStyle("Name", fontName=REGULAR, fontSize=24, leading=28, textColor=INK, spaceAfter=3),
    "title": ParagraphStyle("Title", fontName=REGULAR, fontSize=10.1, leading=13.5, textColor=MUTED, spaceAfter=7),
    "contact": ParagraphStyle("Contact", fontName=REGULAR, fontSize=9.0, leading=12, textColor=GREEN),
    "section": ParagraphStyle("Section", fontName=BOLD, fontSize=10.4, leading=13, textColor=INK, spaceBefore=10, spaceAfter=6),
    "entry": ParagraphStyle("Entry", fontName=BOLD, fontSize=9.4, leading=12, textColor=INK),
    "detail": ParagraphStyle("Detail", fontName=REGULAR, fontSize=8.6, leading=11.5, textColor=MUTED),
    "bullet": ParagraphStyle("Bullet", fontName=REGULAR, fontSize=8.8, leading=11.6, textColor=INK, leftIndent=9, firstLineIndent=-7, spaceAfter=2),
    "body": ParagraphStyle("Body", fontName=REGULAR, fontSize=9.1, leading=12, textColor=INK),
    "date": ParagraphStyle("Date", fontName=REGULAR, fontSize=8.7, leading=11.2, textColor=MUTED, alignment=TA_RIGHT),
}
flow = []


def para(content: str, style: str = "body") -> Paragraph:
    return Paragraph(content, ST[style])


def section(title: str) -> None:
    flow.append(para(escape(title.upper()), "section"))
    flow.append(HRFlowable(width="100%", thickness=0.7, color=LINE, spaceAfter=6))


def bullet(text: str) -> Paragraph:
    return para("&#8226; " + escape(text), "bullet")


def date_fmt(value: str | None) -> str:
    if not value or str(value).lower() in ("present", "current"):
        return "Present"
    text = str(value)
    try:
        return datetime.strptime(text, "%Y-%m").strftime("%b %Y")
    except ValueError:
        return text


def date_range(entry: dict) -> str:
    start, end = str(entry.get("start_date", "")), str(entry.get("end_date", ""))
    if not start:
        return str(entry.get("date", ""))
    if end and end not in ("present", "Present") and start[:4] == end[:4]:
        return date_fmt(start).replace(" " + start[:4], "") + " – " + date_fmt(end)
    return date_fmt(start) + " – " + date_fmt(end)


def entry(title: str, detail: str, when: str = "", bullets: list[str] | None = None) -> None:
    table = Table([[para(escape(title), "entry"), para(escape(when), "date")]], colWidths=[420, 108])
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))
    block = [table]
    if detail:
        block.append(para(escape(detail), "detail"))
    for item in bullets or []:
        block.append(bullet(item))
    block.append(Spacer(1, 4))
    flow.append(KeepTogether(block))


flow.append(para(escape(CV["name"]).upper(), "name"))
flow.append(para("M.S. Computer Science, NYU Courant  /  Robot Learning · Imitation Learning · Manipulation", "title"))
email = escape(CV.get("email", ""))
website = escape(CV.get("website", ""))
flow.append(para(f'<link href="mailto:{email}">{email}</link>  |  <link href="{website}">jiyajiwon.github.io</link>  |  <link href="https://github.com/Jiyajiwon">GitHub</link>  |  <link href="https://www.linkedin.com/in/jiwonryu31/">LinkedIn</link>', "contact"))
flow.append(Spacer(1, 6))

sections = CV["sections"]
section("Research Interests")
for item in sections.get("Research Interests", []):
    if item.get("bullet"):
        flow.append(para(escape(item["bullet"]), "body"))

section("Education")
for item in sections.get("Education", []):
    title = item["institution"]
    detail = " in ".join(filter(None, [item.get("degree", ""), item.get("area", "")]))
    if item.get("location"):
        detail += "  |  " + item["location"]
    entry(title, detail, date_range(item), item.get("highlights", []))

section("Research & Professional Experience")
for item in sections.get("Experience", []):
    title = item["position"] + " — " + item["company"]
    entry(title, item.get("location", ""), date_range(item), item.get("highlights", []))

# A deliberate page break gives an easy-to-scan two-page CV.
flow.append(PageBreak())
section("Selected Projects")
for item in sections.get("Projects", []):
    entry(item["name"], "  /  ".join(item.get("keywords", [])), item.get("year", ""), item.get("highlights", []))
section("Selected Presentations")
for item in sections.get("Presentations", []):
    if item.get("bullet"):
        flow.append(bullet(item["bullet"]))
section("Selected Honors")
for item in sections.get("Awards", []):
    flow.append(bullet(f'{item["title"]} — {item.get("awarder", "")}, {item.get("date", "")[:4]}'))
section("Technical Skills")
for item in sections.get("Skills", []):
    value = ", ".join(item.get("keywords", []))
    flow.append(para(f'<b>{escape(item["name"])}:</b> {escape(value)}', "body"))


def footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setStrokeColor(LINE)
    canvas.line(42, 33, 570, 33)
    canvas.setFillColor(MUTED)
    canvas.setFont(REGULAR, 8)
    canvas.drawString(42, 22, "JIWON RYU  /  ACADEMIC CURRICULUM VITAE  /  NOVEMBER 2026")
    canvas.drawRightString(570, 22, str(doc.page))
    canvas.restoreState()


OUT.parent.mkdir(parents=True, exist_ok=True)
doc = SimpleDocTemplate(
    str(OUT), pagesize=letter, leftMargin=42, rightMargin=42,
    topMargin=37, bottomMargin=43,
    title="Jiwon Ryu | Academic Curriculum Vitae (November 2026)", author=CV["name"],
)
doc.build(flow, onFirstPage=footer, onLaterPages=footer)
print(f"Created {OUT}")
