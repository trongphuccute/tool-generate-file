class DocumentContext:
    """
    Context chỉ chứa dữ liệu đã verified.
    Không validate lại.
    """
    def __init__(self, project, partner, contract):
        self.project = project
        self.partner = partner
        self.contract = contract
