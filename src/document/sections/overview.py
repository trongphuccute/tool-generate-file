def build_overview(document, project):
    document.add_heading("1. Project Overview", level=1)

    document.add_paragraph(f"Project Name: {project.name}")
    document.add_paragraph(f"Start Date: {project.start_date}")
    document.add_paragraph(f"End Date: {project.end_date}")
    document.add_paragraph(f"Budget: {project.budget:,} {project.currency}")
