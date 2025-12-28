from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class VerificationError:
    code: str
    message: str


@dataclass(frozen=True)
class VerificationResult:
    passed: bool
    errors: List[VerificationError]

