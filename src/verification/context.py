from dataclasses import dataclass
from src.domain.project import Project
from src.domain.partner import Partner
from src.domain.contract import Contract


@dataclass(frozen=True)
class VerificationContext:
    project: Project
    partner: Partner
    contract: Contract

    @classmethod
    def sample(cls):
        project = Project(
            code="PRJ001",
            name="Sample Project",
            description="Demo project",
            budget=1_000_000_000,
            currency="USD",
            start_date="2025-01-01",
            end_date="2025-12-31",
        )

        partner = Partner(
            name="Foreign Partner Ltd.",
            country="US",
        )

        contract = Contract(
            number="CTR-2025-001",
            sign_date="2025-01-05",
            currency="USD",
            total_value=1_000_000_000,
        )

        return cls(
            project=project,
            partner=partner,
            contract=contract,
        )
