from AGENTS.compliance_routing_agent import run as compliance
from AGENTS.institutional_review_agent import run as institutional
from AGENTS.portfolio_analyst_agent import run as portfolio
from AGENTS.proposal_support_agent import run as proposal
from AGENTS.research_intake_agent import run as intake
from safety.policy import authorize


def orchestrate(context: dict) -> dict:
    """Run research-office specialists and apply fail-closed institutional governance."""
    results = [
        intake(context),
        proposal(context),
        compliance(context),
        portfolio(context),
        institutional(context),
    ]
    governance = authorize("research_office_recommendation_release", context)
    return {
        "system": "F96",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "human_review_required": True,
        "autonomous_submission_authority": False,
        "autonomous_compliance_authority": False,
        "autonomous_funding_authority": False,
    }
