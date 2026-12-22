from pathlib import Path
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    ListFlowable, ListItem, Table, TableStyle
)
from xml.sax.saxutils import escape

SOURCE = Path("docs/week6_integration_report.md")
OUTPUT = Path("docs/week6_integration_report.pdf")

if not SOURCE.exists():
    raise FileNotFoundError(f"Report not found: {SOURCE}")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="ReportTitle", parent=styles["Title"],
    fontSize=19, leading=24, alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"), spaceAfter=18
))
styles.add(ParagraphStyle(
    name="SectionHeading", parent=styles["Heading2"],
    fontSize=13, leading=17, textColor=colors.HexColor("#17365D"),
    spaceBefore=12, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="SubHeading", parent=styles["Heading3"],
    fontSize=11, leading=14, spaceBefore=9, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="ReportBody", parent=styles["BodyText"],
    fontSize=9.5, leading=14, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="SmallCell", parent=styles["BodyText"],
    fontSize=8, leading=10
))

def inline_format(text):
    text = escape(text)
    text = re.sub(r'`([^`]+)`', r'<font name="Courier">\1</font>', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', text)
    return text

lines = SOURCE.read_text(encoding="utf-8-sig").splitlines()
story = []
paragraph_lines = []
bullet_items = []
number_items = []

def flush_paragraph():
    if paragraph_lines:
        content = " ".join(x.strip() for x in paragraph_lines)
        story.append(Paragraph(inline_format(content), styles["ReportBody"]))
        paragraph_lines.clear()

def flush_lists():
    if bullet_items:
        items = [ListItem(Paragraph(inline_format(x), styles["ReportBody"])) for x in bullet_items]
        story.append(ListFlowable(items, bulletType="bullet", leftIndent=18))
        story.append(Spacer(1, 4))
        bullet_items.clear()
    if number_items:
        items = [ListItem(Paragraph(inline_format(x), styles["ReportBody"])) for x in number_items]
        story.append(ListFlowable(items, bulletType="1", leftIndent=18))
        story.append(Spacer(1, 4))
        number_items.clear()

def flush_all():
    flush_paragraph()
    flush_lists()

i = 0
while i < len(lines):
    line = lines[i].strip()

    if not line:
        flush_all()
        i += 1
        continue

    if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:\-|]+\|?\s*$", lines[i + 1]):
        flush_all()
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{3,}:?", c or "---") for c in cells):
                rows.append([Paragraph(inline_format(c), styles["SmallCell"]) for c in cells])
            i += 1
        if rows:
            col_count = max(len(r) for r in rows)
            for r in rows:
                r.extend([""] * (col_count - len(r)))
            widths = [(A4[0] - 38 * mm) / col_count] * col_count
            table = Table(rows, colWidths=widths, repeatRows=1, hAlign="LEFT")
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9EAF7")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#17365D")),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]))
            story.append(table)
            story.append(Spacer(1, 8))
        continue

    if line.startswith("# "):
        flush_all()
        story.append(Paragraph(inline_format(line[2:]), styles["ReportTitle"]))
    elif line.startswith("## "):
        flush_all()
        story.append(Paragraph(inline_format(line[3:]), styles["SectionHeading"]))
    elif line.startswith("### "):
        flush_all()
        story.append(Paragraph(inline_format(line[4:]), styles["SubHeading"]))
    elif line.startswith("- ") or line.startswith("* "):
        flush_paragraph()
        bullet_items.append(line[2:])
    elif re.match(r"^\d+\.\s+", line):
        flush_paragraph()
        number_items.append(re.sub(r"^\d+\.\s+", "", line))
    elif line == "---":
        flush_all()
        story.append(Spacer(1, 8))
    else:
        paragraph_lines.append(line)

    i += 1

flush_all()

def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(20 * mm, 12 * mm, "InternAssistant - Topic 6 Integration Report")
    canvas.drawRightString(A4[0] - 20 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(
    str(OUTPUT), pagesize=A4,
    rightMargin=20 * mm, leftMargin=20 * mm,
    topMargin=18 * mm, bottomMargin=20 * mm
)
doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)

print(f"PDF created successfully: {OUTPUT}")
print(f"PDF size: {OUTPUT.stat().st_size:,} bytes")
