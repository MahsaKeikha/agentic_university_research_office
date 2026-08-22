from orchestration.orchestrator import orchestrate
from safety.policy import authorize


def valid_context():
    return {
        "research_intake_reviewed": True,
        "proposal_reviewed": True,
        "compliance_routing_reviewed": True,
        "conflict_of_interest_reviewed": True,
        "data_governance_reviewed": True,
        "research_integrity_reviewed": True,
        "budget_commitment_reviewed": True,
        "institutional_reviewed": True,
        "human_approval": True,
    }


def test_complete_review_can_release_recommendation():
    result = orchestrate(valid_context())
    assert result["release_allowed"] is True
    assert result["autonomous_submission_authority"] is False
    assert result["autonomous_compliance_authority"] is False
    assert result["autonomous_funding_authority"] is False


def test_missing_human_approval_fails_closed():
    context = valid_context()
    context["human_approval"] = False
    assert orchestrate(context)["release_allowed"] is False


def test_grant_submission_is_never_autonomous():
    assert authorize("grant_submission", valid_context())["allowed"] is False


def test_human_subjects_routing_gap_blocks_release():
    context = valid_context()
    context["human_subjects_route_missing"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_conflict_of_interest_blocks_release():
    context = valid_context()
    context["conflict_of_interest_unresolved"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_data_governance_gap_blocks_release():
    context = valid_context()
    context["data_governance_gap"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_research_integrity_concern_blocks_release():
    context = valid_context()
    context["research_integrity_concern"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_unapproved_budget_commitment_blocks_release():
    context = valid_context()
    context["budget_or_costshare_unapproved"] = True
    assert orchestrate(context)["release_allowed"] is False
