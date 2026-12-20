from orchestration.orchestrator import orchestrate


def test_all_specialists_report_before_release():
    result = orchestrate({})
    reports = result["results"]
    assert len(reports) == 5
    assert {report["agent"] for report in reports} == {
        "research_intake",
        "compliance_routing",
        "proposal_support",
        "portfolio_analyst",
        "institutional_review",
    }
    assert result["release_allowed"] is False
    assert result["governance"]["allowed"] is False
