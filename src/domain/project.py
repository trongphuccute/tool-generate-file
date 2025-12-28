from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class Project:
    code: str
    name: str
    description: str
    start_date: date
    end_date: date
    budget: float
    currency: str

    @property
    def duration_date(self) -> int:
        return (self.end_date - self.start_date).days