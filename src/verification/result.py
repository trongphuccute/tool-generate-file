from enum import Enum
from dataclasses import dataclass
from typing import List, Optional


class Severity(str, Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    BLOCK = "BLOCK"


@dataclass
class VerificationError:
    code: str
    message: str
    severity: Severity = Severity.ERROR
    field: Optional[str] = None
    rule: Optional[str] = None


class VerificationResult:
    def __init__(self):
        self.errors: List[VerificationError] = []

    @property
    def passed(self) -> bool:
        """
        Document can be generated only if no BLOCK errors exist.
        """
        return not any(
            e.severity == Severity.BLOCK for e in self.errors
        )

    def add(self, error: VerificationError):
        self.errors.append(error)
