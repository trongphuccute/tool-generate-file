from datetime import datetime
from src.domain.project import Project
from src.domain.partner import Partner
from src.domain.contract import Contract


def parse_date(value: str):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(f"Invalid date format: {value}, expected YYYY-MM-DD")


def normalize_project(data: dict) -> Project:
    return Project(
        code=data["code"].strip(),
        name=data["name"].strip(),
        description=data["description"].strip(),  
        start_date=parse_date(data["start_date"]),
        end_date=parse_date(data["end_date"]),
        budget=int(data["budget"]),
        currency=data.get("currency", "VND"),
    )


def normalize_partner(data: dict) -> Partner:
    return Partner(
        name=data["name"].strip(),
        country=data["country"].strip(),
    )


def normalize_contract(data: dict) -> Contract:
    return Contract(
        number=data["number"].strip(),
        sign_date=parse_date(data["sign_date"]),
        total_value=float(data["total_value"]),
        currency=data.get("currency", "VND"),
    )
