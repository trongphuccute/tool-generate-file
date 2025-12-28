from dataclasses import dataclass


@dataclass(frozen=True)
class Partner:
    name: str
    country: str

    @property
    def is_foreign(self) -> bool:
        return self.country.upper() != "VN"
