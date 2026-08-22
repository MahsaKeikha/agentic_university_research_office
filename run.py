from orchestration.orchestrator import orchestrate

REFERENCE_CONTEXT = {
    "project": "research office coordination",
    "institutional_context": "university",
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

if __name__ == "__main__":
    print(orchestrate(REFERENCE_CONTEXT))
