from src.rules.base_rule import BaseRule, RuleViolation
from src.verification.context import VerificationContext


class ForeignPartnerCurrencyRule(BaseRule):
    code = "LEGAL_PARTNER_002"
    description = "Foreign partner contracts must not use VND"

    def check(self, ctx: VerificationContext):
        if ctx.partner.is_foreign and ctx.contract.currency == "VND":
            raise RuleViolation(
                self.code,
                "Foreign partner contract must not use VND"
            )
