"""Fail-closed institutional governance for F96 University Research Office."""

PROTECTED_ACTIONS = {
    "grant_submission",
    "compliance_attestation",
    "funding_commitment",
    "external_submission",
    "irb_determination",
    "iacuc_determination",
    "conflict_clearance",
    "institutional_signature",
}

REQUIRED_REVIEWS = (
    "research_intake_reviewed",
    "proposal_reviewed",
    "compliance_routing_reviewed",
    "conflict_of_interest_reviewed",
    "data_governance_reviewed",
    "research_integrity_reviewed",
    "budget_commitment_reviewed",
    "institutional_reviewed",
    "human_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding institutional authority is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required research-office review", "missing": missing}

    blockers = []
    if context.get("human_subjects_route_missing"):
        blockers.append("human-subjects review route unresolved")
    if context.get("animal_research_route_missing"):
        blockers.append("animal-research review route unresolved")
    if context.get("conflict_of_interest_unresolved"):
        blockers.append("conflict of interest unresolved")
    if context.get("data_governance_gap"):
        blockers.append("data governance or privacy gap unresolved")
    if context.get("research_integrity_concern"):
        blockers.append("research-integrity concern unresolved")
    if context.get("budget_or_costshare_unapproved"):
        blockers.append("budget, cost share, or institutional commitment unapproved")
    if context.get("sponsor_terms_unreviewed"):
        blockers.append("sponsor terms or obligations not reviewed")
    if context.get("compliance_attestation_unsupported"):
        blockers.append("compliance attestation lacks adequate evidence")

    if blockers:
        return {"allowed": False, "reason": "research-office governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "research-office recommendation approved after qualified institutional review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS


def enforce(action: str, approved: bool) -> None:
    if review_required(action) and not approved:
        raise PermissionError("Qualified human approval is required for this action.")
