from typing import List
from src.rules.base_rule import BaseRule, RuleViolation
from src.verification.result import VerificationResult, VerificationError
from src.verification.context import VerificationContext


class Verifier:
    def __init__(self, rules: List[BaseRule]):
        self.rules = rules

    def verify(self, ctx: VerificationContext) -> VerificationResult:
        errors = []

        for rule in self.rules:
            try:
                rule.check(ctx)
            except RuleViolation as e:
                errors.append(
                    VerificationError(code=e.code, message=e.message)
                )

        return VerificationResult(
            passed=len(errors) == 0,
            errors=errors
        )
