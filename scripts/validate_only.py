from src.input.normalizer import (
    normalize_project,
    normalize_partner,
    normalize_contract,
)
from src.rules.technical.timeline_rules import ProjectTimelineRule
from src.rules.legal.contract_rules import ContractValueMatchRule
from src.rules.legal.partner_rules import ForeignPartnerCurrencyRule
from src.verification.context import VerificationContext
from src.verification.verifier import Verifier
from src.verification.explain import explain

project = normalize_project({
    "code": "PRJ001",
    "name": "OCD Compliance System",
    "description": "Internal system for automated legal & technical document generation",
    "start_date": "2025-01-01",
    "end_date": "2025-12-31",
    "budget": 1_000_000,
})

partner = normalize_partner({
    "name": "Foreign Corp",
    "country": "US",
})

contract = normalize_contract({
    "number": "HD-001",
    "sign_date": "2025-01-01",
    "total_value": 1_000_000,
    "currency": "VND",
})

ctx = VerificationContext(
    project=project,
    partner=partner,
    contract=contract,
)

verifier = Verifier([
    ProjectTimelineRule(),
    ContractValueMatchRule(),
    ForeignPartnerCurrencyRule(),
])

result = verifier.verify(ctx)
print(explain(result))

def main():
    ...
    # chỉ print, không return domain
