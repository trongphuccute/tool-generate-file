from dataclasses import dataclass
from datetime import date  

@dataclass(frozen=True)
class Contract:
    number: str
    sign_date: date
    total_value: float
    currency: str
    
    