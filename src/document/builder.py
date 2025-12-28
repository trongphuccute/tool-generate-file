from docx import Document

from src.document.styles import apply_base_style, add_page_number
from src.document.sections.cover import build_cover
from src.document.sections.overview import build_overview


class DocumentBuilder:
    def __init__(self, project, partner, contract):
        self.project = project
        self.partner = partner
        self.contract = contract

    def build(self, output_path: str):
        document = Document()

        apply_base_style(document)
        add_page_number(document)

        build_cover(document, self.project)
        build_overview(document, self.project)

        document.save(output_path)
