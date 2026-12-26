import math
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape
from zipfile import ZIP_DEFLATED, ZipFile

from core.config import ASSETS, VERSION

from .report import fmt


def word(path, data, pages):
    from docx import Document
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Pt, RGBColor

    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Inches(1)
    for key, size in [("Normal", 12), ("Heading 1", 16)]:
        style = doc.styles[key]
        style.font.name = "Times New Roman"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.space_after = Pt(6)
        style.paragraph_format.line_spacing = 1.1
    sec.header.paragraphs[0].add_run(data[0]).bold = True
    foot = sec.footer.paragraphs[0]
    foot.add_run(
        f"Universal Antenna Designer    /    {VERSION}                                       "
    )
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    foot._p.append(field)
    for i, (title, cols, rows, note, img) in enumerate(pages):
        h = doc.add_heading(str(title), 1)
        h.paragraph_format.page_break_before = bool(i)
        h.paragraph_format.space_before = Pt(0)
        if rows:
            t = doc.add_table(rows=0, cols=len(cols))
            t.style = "Table Grid"
            t.autofit = False
            for c, sz in zip(
                t.columns, [2.55, 3, 0.95] if len(cols) == 3 else [1.3] * 5
            ):
                c.width = Inches(sz)
            for n, row in enumerate([cols] + rows):
                tr = t.add_row()
                if not n:
                    tr._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
                for cell, val in zip(tr.cells, row):
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.space_before = Pt(2)
                    p.add_run(fmt(val)).bold = not n
        doc.add_paragraph(note)
        if img:
            doc.add_picture(BytesIO(img), width=Inches(6.25))
    doc.save(path)


def pdf(path, data, pages):
    from matplotlib import get_data_path
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (
        Image,
        PageBreak,
        Paragraph,
        SimpleDocTemplate,
        Spacer,
        Table,
        TableStyle,
    )

    for name, suffix in [("UAD", ""), ("UADB", "-Bold")]:
        pdfmetrics.registerFont(
            TTFont(
                name,
                str(
                    Path(get_data_path())
                    / "fonts"
                    / "ttf"
                    / ("DejaVuSans" + suffix + ".ttf")
                ),
            )
        )
    doc = SimpleDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=65,
        bottomMargin=55,
    )

    def frame(c, d):
        c.setFont("UADB", 10)
        c.setFillColor(colors.HexColor("#16536b"))
        c.drawString(60, 752, data[0])
        c.setFont("UAD", 9)
        c.drawString(60, 32, f"Universal Antenna Designer   /   v{VERSION}")
        c.drawRightString(552, 32, str(d.page))

    def para(text, bold=False, size=10):
        return Paragraph(
            escape(fmt(text)),
            ParagraphStyle(
                "item",
                fontName="UADB" if bold else "UAD",
                fontSize=size,
                leading=size + 4,
                textColor=colors.HexColor("#163247"),
            ),
        )

    story = []
    for i, (title, cols, rows, note, img) in enumerate(pages):
        if i:
            story.append(PageBreak())
        story.extend([para(title, True, 18), Spacer(1, 14)])
        if rows:
            table = Table(
                [[para(v, n == 0) for v in row] for n, row in enumerate([cols] + rows)],
                colWidths=[190, 221, 81] if len(cols) == 3 else [98.4] * 5,
                repeatRows=1,
            )
            table.setStyle(
                TableStyle(
                    [
                        (
                            "ROWBACKGROUNDS",
                            (0, 1),
                            (-1, -1),
                            [colors.white, colors.HexColor("#f2f6fa")],
                        ),
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#d6e7ef")),
                        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ]
                )
            )
            story.append(table)
        story.extend([Spacer(1, 12), para(note), Spacer(1, 12)])
        if img:
            pic = Image(BytesIO(img))
            pic.drawHeight = 460 * pic.imageHeight / pic.imageWidth
            pic.drawWidth = 460
            story.append(pic)
    doc.build(story, onFirstPage=frame, onLaterPages=frame)


def excel(path, data, pages):
    # Populate a bundled workbook with static values. Never evaluate input as formulas.
    ns = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    ET.register_namespace("x", ns)

    def x(name):
        return "{" + ns + "}" + name

    def write(cell, value):
        if isinstance(value, (float, int)) and math.isfinite(value):
            cell.set("t", "n")
            ET.SubElement(cell, x("v")).text = str(value)
        else:
            cell.set("t", "inlineStr")
            ET.SubElement(ET.SubElement(cell, x("is")), x("t")).text = fmt(value)

    with (
        ZipFile(ASSETS / "templates" / "report.xlsx") as src,
        ZipFile(path, "w", ZIP_DEFLATED) as out,
    ):
        tables = {
            f"xl/worksheets/sheet{i}.xml": rows for i, rows in enumerate(data[2], 1)
        }
        for file in src.namelist():
            raw = src.read(file)
            if file in tables:
                root = ET.fromstring(raw)
                sheet = root.find(x("sheetData"))
                sheet[1][0][0].text = data[0]
                sample = sheet[-1]
                sheet.remove(sample)
                rows = tables[file]
                if len(rows) > 1048571:
                    raise ValueError("Vượt giới hạn hàng Excel. Chia nhỏ bộ dữ liệu.")
                for idx, values in enumerate(rows, 6):
                    row = ET.SubElement(sheet, x("row"), r=str(idx))
                    for proto, val in zip(sample, values):
                        write(
                            ET.SubElement(
                                row,
                                x("c"),
                                r=proto.get("r")[0] + str(idx),
                                s=proto.get("s"),
                            ),
                            val,
                        )
                dim = root.find(x("dimension"))
                if dim is not None:
                    dim.set("ref", "B2:" + sample[-1].get("r")[0] + str(5 + len(rows)))
                raw = ET.tostring(root, encoding="utf-8", xml_declaration=True)
            out.writestr(file, raw)
