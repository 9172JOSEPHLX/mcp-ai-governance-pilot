from mcp.server.fastmcp import FastMCP

from mcp_ai_governance_pilot.validators import (
    check_required_documents_logic,
    classify_project_risk_logic,
)

mcp = FastMCP("MCP AI Governance Pilot")

DOCUMENTS = {
    "validation_summary.md": "# Validation Summary\nStatus: WARN\nMissing cybersecurity review.\n",
    "project_status_report.md": "# Project Status\nMCP pilot completed. Inspector tests pending.\n",
}

RISK_REGISTER = {
    "project_id": "mcp-pilot-001",
    "risks": [
        {
            "id": "R1",
            "label": "Missing timeout policy",
            "severity": "MEDIUM",
        },
        {
            "id": "R2",
            "label": "Read-only pilot scope",
            "severity": "LOW",
        },
    ],
}


@mcp.resource("project://documents", mime_type="application/json")
def list_documents() -> list[str]:
    """Return the list of available project governance documents."""
    return list(DOCUMENTS.keys())


@mcp.resource("project://documents/{doc_id}", mime_type="text/plain")
def read_document(doc_id: str) -> str:
    """
    Read one project governance document by document ID.

    Args:
        doc_id: Document identifier, for example "validation_summary.md".
    """
    if doc_id not in DOCUMENTS:
        raise ValueError(f"Document not found: {doc_id}")

    return DOCUMENTS[doc_id]


@mcp.resource("project://risk-register", mime_type="application/json")
def read_risk_register() -> dict:
    """Return the project risk register."""
    return RISK_REGISTER


@mcp.tool()
def check_required_documents(project_id: str) -> dict:
    """
    Check whether required project governance documents are available.

    Args:
        project_id: Project identifier to include in the result.
    """
    required = {
        "validation_summary.md",
        "project_status_report.md",
    }

    return check_required_documents_logic(
        project_id=project_id,
        required_documents=required,
        available_documents=set(DOCUMENTS.keys()),
    )


@mcp.tool()
def classify_project_risk(project_id: str) -> dict:
    """
    Classify project risk level from the risk register.

    Args:
        project_id: Project identifier to include in the result.
    """
    return classify_project_risk_logic(
        project_id=project_id,
        risks=RISK_REGISTER["risks"],
    )


@mcp.prompt(name="prepare_stakeholder_brief")
def prepare_stakeholder_brief(project_id: str):
    """
    Prepare a reusable stakeholder brief prompt for an AI model.

    Args:
        project_id: Project identifier used in the generated prompt.
    """
    return [
        {
            "role": "user",
            "content": (
                f"Prepare a concise stakeholder brief for project {project_id}. "
                "Use the available validation summary, project status, and risk register. "
                "Highlight readiness, missing controls, risks, and next actions. "
                "Keep the response structured, factual, and suitable for a technical stakeholder."
            ),
        }
    ]


if __name__ == "__main__":
    mcp.run()
