from dataclasses import dataclass
from src.domain.project import Project
from src.domain.partner import Partner
from src.domain.contract import Contract


@dataclass(frozen=True)
class VerificationContext:
    project: Project
    partner: Partner
    contract: Contract
