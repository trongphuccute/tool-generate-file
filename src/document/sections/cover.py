from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def build_cover(doc, ctx):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = p.add_run(ctx.project.name)
    run.bold = True
    run.font.size = Pt(20)

    doc.add_page_break()
    
def build_cover(document, project):
    document.add_paragraph("\n" * 6)

    title = document.add_paragraph(project.name)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.runs[0].font.size = Pt(18)
    title.runs[0].bold = True

    code = document.add_paragraph(f"Project Code: {project.code}")
    code.alignment = WD_ALIGN_PARAGRAPH.CENTER

    document.add_page_break()