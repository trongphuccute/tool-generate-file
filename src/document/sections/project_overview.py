def build_project_overview(doc, ctx):
    doc.add_heading("1. Project Overview", level=1)

    doc.add_paragraph(f"Project Code: {ctx.project.code}")
    doc.add_paragraph(f"Description: {ctx.project.description}")
    doc.add_paragraph(f"Duration: {ctx.project.start_date} → {ctx.project.end_date}")
