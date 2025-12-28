from src.rules.base_rule import BaseRule, RuleViolation
from src.verification.context import VerificationContext


class ContractValueMatchRule(BaseRule):
    code = "LEGAL_CONTRACT_001"
    description = "Contract value must match project budget"

    def check(self, ctx: VerificationContext):
        if ctx.contract.total_value != ctx.project.budget:
            raise RuleViolation(
                self.code,
                "Contract total value does not match project budget"
            )
