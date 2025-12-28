def test_foreign_partner_cannot_use_vnd():
    project = make_project()
    partner = make_foreign_partner()
    contract = make_contract(currency="VND")

    result = verify_all(project, partner, contract)

    assert not result.ok
    assert any(e.code == "LEGAL_PARTNER_002" for e in result.errors)
