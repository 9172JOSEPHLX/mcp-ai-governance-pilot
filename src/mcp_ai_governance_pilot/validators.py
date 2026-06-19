def check_required_documents_logic(
    project_id: str,
    required_documents: set[str],
    available_documents: set[str],
) -> dict:
    """Return PASS when all required documents are available, otherwise WARN."""
    missing = sorted(required_documents - available_documents)

    return {
        "project_id": project_id,
        "status": "PASS" if not missing else "WARN",
        "missing_documents": missing,
        "available_documents": sorted(available_documents),
    }


def classify_project_risk_logic(project_id: str, risks: list[dict]) -> dict:
    """Classify project risk level based on risk severities."""
    severities = [risk.get("severity", "LOW").upper() for risk in risks]

    if "HIGH" in severities:
        level = "HIGH"
    elif "MEDIUM" in severities:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "project_id": project_id,
        "risk_level": level,
        "risk_count": len(risks),
        "severities": severities,
    }
