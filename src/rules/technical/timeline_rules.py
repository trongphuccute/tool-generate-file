from src.rules.base_rule import BaseRule, RuleViolation
from src.verification.context import VerificationContext


class ProjectTimelineRule(BaseRule):
    code = "TECH_TIMELINE_001"
    description = "Project end date must be after start date"

    def check(self, ctx: VerificationContext):
        if ctx.project.end_date <= ctx.project.start_date:
            raise RuleViolation(
                self.code,
                "Project end date must be after start date"
            )
