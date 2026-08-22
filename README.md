# F96 | Agentic University Research Office | L3 Gold Standard | v1.0

A governed multi-agent reference system for university research intake, proposal support, compliance routing, portfolio analysis, and institutional review coordination.

## Five-agent architecture

- Research Intake Agent
- Proposal Support Agent
- Compliance Routing Agent
- Portfolio Analyst
- Institutional Review Agent

## Gold-standard institutional governance

F96 is fail closed. Release of a research-office recommendation requires reviewed research intake, proposal support, compliance routing, conflict-of-interest review, data governance, research integrity, budget and institutional commitments, institutional review, and explicit qualified-human approval.

Release is blocked for unresolved human-subjects or animal-research routing, unresolved conflicts of interest, data-governance or privacy gaps, research-integrity concerns, unapproved budget or cost-share commitments, unreviewed sponsor terms, or unsupported compliance attestations.

The reference system cannot autonomously submit grants, sign institutional attestations, commit funds or cost share, make IRB or IACUC determinations, clear conflicts of interest, provide institutional signatures, or submit externally on behalf of the university.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out research-office governance suite.
