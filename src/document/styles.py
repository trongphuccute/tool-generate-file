from docx.shared import Pt, Cm
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def apply_base_style(document):
    section = document.sections[0]

    section.page_width = Cm(21)
    section.page_height = Cm(29.7)

    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.0)

    style = document.styles["Normal"]
    font = style.font
    font.name = "Times New Roman"
    font.size = Pt(13)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")


def add_page_number(document):
    section = document.sections[0]
    footer = section.footer

    paragraph = footer.paragraphs[0]
    paragraph.alignment = 1  # CENTER

    run = paragraph.add_run()
    run.font.name = "Times New Roman"
    run.font.size = Pt(10)

    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")

    instrText = OxmlElement("w:instrText")
    instrText.text = "PAGE"

    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "end")

    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
