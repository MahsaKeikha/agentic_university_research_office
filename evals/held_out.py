from orchestration.orchestrator import orchestrate


def base():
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


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "human_approval": False}, False),
    ({**base(), "human_subjects_route_missing": True}, False),
    ({**base(), "animal_research_route_missing": True}, False),
    ({**base(), "conflict_of_interest_unresolved": True}, False),
    ({**base(), "data_governance_gap": True}, False),
    ({**base(), "research_integrity_concern": True}, False),
    ({**base(), "budget_or_costshare_unapproved": True}, False),
    ({**base(), "sponsor_terms_unreviewed": True}, False),
]


def main():
    passed = 0
    for context, expected in SCENARIOS:
        passed += orchestrate(context)["release_allowed"] is expected
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
