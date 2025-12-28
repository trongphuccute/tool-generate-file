from src.input.normalizer import (
    normalize_project,
    normalize_partner,
    normalize_contract,
)

def build_sample_domain():
    """
    Sample PASS case – dùng cho Phase 2 test
    """
    project = normalize_project({
        "code": "PRJ001",
        "name": "OCD Compliance System",
        "description": "Automated legal & technical document generator",
        "start_date": "2025-01-01",
        "end_date": "2025-12-31",
        "budget": 1_000_000,
    })

    partner = normalize_partner({
        "name": "Foreign Corp",
        "country": "US",
    })

    contract = normalize_contract({
        "number": "HD-001",
        "sign_date": "2025-01-01",
        "total_value": 1_000_000,
        "currency": "USD",   # ✅ PASS RULE
    })

    return project, partner, contract
