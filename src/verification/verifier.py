from typing import List

from src.rules.base_rule import BaseRule, RuleViolation
from src.verification.context import VerificationContext
from src.verification.result import (
    VerificationResult,
    VerificationError,
    Severity,
)


class Verifier:
    def __init__(self, rules: List[BaseRule]):
        self.rules = rules

    def verify(self, ctx: VerificationContext) -> VerificationResult:
        result = VerificationResult()

        for rule in self.rules:
            try:
                rule.check(ctx)
            except RuleViolation as e:
                result.add(
                    VerificationError(
                        code=e.code,
                        message=e.message,
                        severity=e.severity if hasattr(e, "severity") else Severity.ERROR,
                        field=getattr(e, "field", None),
                        rule=rule.__class__.__name__,
                    )
                )

        return result

from src.rules.legal.partner_rules import ForeignPartnerCurrencyRule

def verify_all(project, partner, contract) -> VerificationResult:
    """
    Single public verification entrypoint.
    Used by CLI, DOCX engine, UI later.
    """
    ctx = VerificationContext(
        project=project,
        partner=partner,
        contract=contract,
    )

    rules = [
        ForeignPartnerCurrencyRule(),
        # thêm rule khác ở đây
    ]

    verifier = Verifier(rules)
    return verifier.verify(ctx)

from src.rules.legal.partner_rules import ForeignPartnerCurrencyRule
from src.rules.legal.contract_rules import ContractValueMatchRule


def build_default_verifier() -> Verifier:
    """
    Build verifier with all default rules (Phase 1 + Phase 2)
    """
    rules = [
        ForeignPartnerCurrencyRule(),
        ContractValueMatchRule(),
        # Sau này thêm rule mới vào đây
        # ProjectTimelineRule(),
        # BudgetConsistencyRule(),
    ]

    return Verifier(rules)