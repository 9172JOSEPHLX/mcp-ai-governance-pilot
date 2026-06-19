from mcp_ai_governance_pilot.validators import (
    check_required_documents_logic,
    classify_project_risk_logic,
)


def test_check_required_documents_pass():
    result = check_required_documents_logic(
        project_id="mcp-pilot-001",
        required_documents={"a.md", "b.md"},
        available_documents={"a.md", "b.md", "c.md"},
    )

    assert result["status"] == "PASS"
    assert result["missing_documents"] == []


def test_check_required_documents_warn():
    result = check_required_documents_logic(
        project_id="mcp-pilot-001",
        required_documents={"a.md", "b.md"},
        available_documents={"a.md"},
    )

    assert result["status"] == "WARN"
    assert result["missing_documents"] == ["b.md"]


def test_classify_project_risk_medium():
    result = classify_project_risk_logic(
        project_id="mcp-pilot-001",
        risks=[
            {"id": "R1", "severity": "LOW"},
            {"id": "R2", "severity": "MEDIUM"},
        ],
    )

    assert result["risk_level"] == "MEDIUM"
    assert result["risk_count"] == 2


def test_classify_project_risk_high():
    result = classify_project_risk_logic(
        project_id="mcp-pilot-001",
        risks=[
            {"id": "R1", "severity": "HIGH"},
            {"id": "R2", "severity": "MEDIUM"},
        ],
    )

    assert result["risk_level"] == "HIGH"
