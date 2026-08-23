# F96 Agentic University Research Office

**Maturity:** L3 Gold Standard  
**Version:** 1.0.0

A governed five-agent reference architecture for university research administration across research intake, proposal readiness, compliance routing, portfolio analysis, institutional review, research integrity, data governance, conflicts of interest, sponsor obligations, budget commitments, and qualified human approval.

F96 is designed as a reusable multi-agent research-office reference for universities, research institutes, sponsored-program offices, research administration teams, and academic units that need structured support for coordinating research proposals without transferring institutional, compliance, financial, or submission authority to an automated system.

This repository supports research administration planning, routing, analysis, and review. It does not autonomously submit grants, sign institutional attestations, commit funds or cost share, make IRB or IACUC determinations, clear conflicts of interest, provide institutional signatures, or submit externally on behalf of a university.

## Research-office lifecycle

```text
research opportunity + investigator context
                 |
                 v
          research intake
                 |
                 v
         proposal support
                 |
                 v
        compliance routing
                 |
                 v
        portfolio analysis
                 |
                 v
      institutional review
                 |
                 v
   qualified human approval
```

The workflow is fail closed. Missing human-subjects or animal-research routing, unresolved conflicts of interest, data-governance or privacy gaps, research-integrity concerns, unapproved budget or cost-share commitments, unreviewed sponsor terms, unsupported compliance attestations, missing review evidence, or missing qualified-human approval remain blockers.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Research Intake Agent | Structures the opportunity, investigator context, deadlines, sponsor requirements, and institutional dependencies | What is being proposed, by whom, to which sponsor, and what institutional processes are implicated? |
| Proposal Support Agent | Reviews proposal readiness, required components, evidence, deadlines, and administrative dependencies | Is the proposal package complete enough to move through institutional review? |
| Compliance Routing Agent | Identifies required compliance pathways and unresolved routing obligations | Which qualified offices or committees must review this activity before institutional action? |
| Portfolio Analyst Agent | Organizes research-portfolio information, dependencies, workload, and institutional context | How does the proposed activity fit within the research portfolio without making binding funding decisions? |
| Institutional Review Agent | Performs an independent readiness and governance review before recommendation release | Are institutional obligations, evidence, approvals, and authority boundaries sufficiently addressed for qualified human action? |

The agents provide structured recommendations and routing support. They do not independently exercise institutional signing, compliance, financial, IRB, IACUC, conflict-clearance, or sponsor-submission authority.

## Repository structure

```text
AGENTS/
├── research_intake_agent.py
├── proposal_support_agent.py
├── compliance_routing_agent.py
├── portfolio_analyst_agent.py
└── institutional_review_agent.py

SKILLS/
├── research_intake.py
├── proposal_readiness.py
├── compliance_routing.py
├── portfolio_analysis.py
└── institutional_review.py

TOOLS/
├── intake_form_tool.py
├── deadline_tracker_tool.py
├── compliance_matrix_tool.py
├── portfolio_tool.py
└── evidence_register_tool.py

orchestration/
memory/
state/
schemas/
prompts/
config/
safety/
observability/
evals/
benchmarks/
examples/
tests/
docs/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The structure separates research-administration reasoning from deterministic intake, deadline, compliance, portfolio, and evidence utilities, while keeping governance, evaluation, state, and observability explicit.

## Research intake

A useful intake record can include:

```text
proposal_id
principal_investigator
co_investigators
academic_unit
sponsor
funding_opportunity
submission_deadline
project_period
research_summary
human_subjects_indicator
animal_research_indicator
data_types
international_components
subawards
consultants
facilities
budget_range
cost_share
institutional_commitments
conflict_disclosures
sponsor_terms
required_approvals
```

Intake should identify missing information rather than silently infer institutional facts.

## Opportunity and sponsor requirements

Proposal planning should preserve the actual sponsor opportunity, solicitation version, deadlines, eligibility requirements, required forms, page limits, certifications, submission method, and institutional obligations.

Sponsor requirements can change. Material requirements should retain source and version information when implementations extend the reference architecture to live sponsor systems.

F96 does not claim that a proposal is sponsor-compliant merely because required fields appear complete.

## Deadline management

`TOOLS/deadline_tracker_tool.py` provides a deterministic surface for deadline tracking.

A research-office workflow can distinguish among:

- sponsor deadline
- institutional routing deadline
- departmental deadline
- subaward deadline
- compliance-review deadline
- internal budget deadline
- final document deadline

Missing an internal deadline can create institutional risk even when the external sponsor deadline has not yet passed.

## Proposal readiness

`SKILLS/proposal_readiness.py` supports structured review of administrative proposal readiness.

Readiness can consider:

- required proposal components
- investigator information
- sponsor instructions
- budget materials
- institutional commitments
- subaward documentation
- facilities and resources
- biosketches or CVs
- current and pending support where applicable
- data-management materials
- compliance routing
- letters and institutional documents
- internal approvals

A readiness assessment is not equivalent to institutional authorization to submit.

## Evidence register

`TOOLS/evidence_register_tool.py` provides a deterministic surface for organizing supporting evidence.

A useful evidence record can preserve:

```text
evidence_id
evidence_type
source
version
date
proposal_component
institutional_owner
review_state
limitations
```

The system should not fabricate sponsor requirements, institutional approvals, compliance determinations, investigator disclosures, or signatures.

## Compliance routing

The Compliance Routing Agent identifies processes that may require review by qualified institutional authorities.

Routing may include, depending on the actual project and institution:

- human-subjects research review
- animal-research review
- biosafety review
- radiation-safety review
- controlled-substance processes
- export-control review
- conflict-of-interest review
- data-security review
- privacy review
- research-security review
- environmental health and safety
- clinical research administration
- intellectual-property review
- contracting or sponsored-program review

F96 routes and surfaces dependencies. It does not make the underlying regulatory or institutional determination.

## Human-subjects research boundary

A project involving people, identifiable private information, biospecimens, interventions, interactions, or other regulated activity may require review by an authorized human-research protection process.

F96 can flag that routing is unresolved. It must not autonomously determine that a project is exempt, non-human-subjects research, approved, or otherwise cleared.

`human_subjects_route_missing` is an explicit fail-closed blocker in the reference governance policy.

## Animal-research boundary

Research involving covered animals may require review by the institution's authorized animal-care and use process.

F96 can identify that animal-research routing is required or unresolved. It must not autonomously approve a protocol or make an IACUC determination.

`animal_research_route_missing` remains a release blocker.

## Conflict of interest

Research administration can involve financial, professional, institutional, or other conflicts requiring disclosure and qualified review.

The system can organize disclosures and routing state, but it cannot clear a conflict of interest.

An unresolved conflict remains a blocker rather than being converted into a low-risk assumption.

## Data governance and privacy

Research proposals may involve sensitive, confidential, regulated, proprietary, or identifiable information.

Review can consider:

- data classification
- collection source
- identifiability
- access controls
- storage environment
- transfer requirements
- retention
- sharing
- deletion
- sponsor restrictions
- institutional policy
- participant privacy
- cross-border considerations

F96 should minimize unnecessary personal information and route unresolved data-governance questions to qualified institutional owners.

A `data_governance_gap` blocks recommendation release.

## Research integrity

Research-office support should preserve research-integrity boundaries.

Potential concerns can include:

- fabricated or falsified information
- unsupported preliminary claims
- manipulated administrative evidence
- plagiarism
- authorship disputes
- undisclosed conflicts
- inappropriate reuse of confidential material
- inaccurate certifications
- misleading institutional representations

F96 does not adjudicate research misconduct. It surfaces unresolved concerns for qualified institutional handling.

A `research_integrity_concern` is a fail-closed blocker.

## Budget review

Proposal budgets can include:

- salary
- fringe benefits
- equipment
- supplies
- travel
- participant costs
- consultants
- subawards
- tuition
- other direct costs
- indirect costs
- cost share

F96 can support administrative review and evidence organization. It does not create institutional authority to commit funds.

## Cost share and institutional commitments

Cost sharing, matching, space, faculty effort, equipment, tuition support, hiring, waived indirect costs, or other commitments can bind an institution.

These commitments require the appropriate authorized institutional process.

`budget_or_costshare_unapproved` blocks recommendation release.

The system must not manufacture approval from budget arithmetic or investigator intent.

## Sponsor terms and obligations

Sponsor terms may create obligations related to:

- intellectual property
- publication
- confidentiality
- data rights
- security
- foreign involvement
- reporting
- indemnification
- governing law
- audits
- cost principles
- deliverables
- research integrity

Unreviewed sponsor terms remain visible as `sponsor_terms_unreviewed` and block release.

F96 is not a substitute for authorized legal, contracting, or sponsored-program review.

## Compliance attestations

Institutional certifications and attestations can create legal, regulatory, or contractual obligations.

The reference system may assemble evidence for review but cannot sign, certify, or attest on behalf of an institution.

A `compliance_attestation_unsupported` state blocks release when adequate evidence is absent.

## Subawards and collaborators

Research proposals may involve subrecipients, consultants, vendors, collaborators, or partner institutions.

Administrative review can consider:

- scope of work
- budget
- institutional documentation
- commitment forms
- indirect-cost treatment
- compliance dependencies
- data exchange
- intellectual-property considerations
- deadlines

F96 should not assume that a collaborator's participation constitutes institutional approval.

## Portfolio analysis

`SKILLS/portfolio_analysis.py` and `TOOLS/portfolio_tool.py` support structured research-portfolio analysis.

Portfolio views can organize:

- proposal volume
- sponsor mix
- research themes
- deadlines
- funding status
- investigator distribution
- compliance dependencies
- institutional commitments
- administrative workload

Portfolio analysis is informational. It does not independently prioritize investigators, award institutional funds, or make employment decisions.

## Institutional review

The Institutional Review Agent provides an independent final review path before recommendation release.

It can check whether:

- intake is complete
- proposal review occurred
- compliance routing was reviewed
- conflicts were reviewed
- data governance was reviewed
- research integrity was reviewed
- budget commitments were reviewed
- institutional review occurred
- human approval exists
- explicit blockers remain

This separation helps avoid allowing the same reasoning process to both prepare and implicitly authorize the proposal.

## Required reviews

The reference policy requires all of the following before a research-office recommendation can be released:

```text
research_intake_reviewed
proposal_reviewed
compliance_routing_reviewed
conflict_of_interest_reviewed
data_governance_reviewed
research_integrity_reviewed
budget_commitment_reviewed
institutional_reviewed
human_approval
```

A missing required review fails closed.

## Fail-closed governance

Reference blockers include:

- human-subjects review route unresolved
- animal-research review route unresolved
- conflict of interest unresolved
- data-governance or privacy gap unresolved
- research-integrity concern unresolved
- budget, cost share, or institutional commitment unapproved
- sponsor terms or obligations unreviewed
- compliance attestation unsupported
- required review missing
- qualified human approval missing

The system should surface the blocker rather than manufacture a complete-looking institutional package.

## Protected actions

The reference safety policy prohibits autonomous execution of:

```text
grant_submission
compliance_attestation
funding_commitment
external_submission
irb_determination
iacuc_determination
conflict_clearance
institutional_signature
```

These actions remain outside reference-system authority even when all review flags are true.

## Human authority boundaries

F96 must not autonomously:

- submit a grant or sponsored proposal
- sign an institutional certification
- make an IRB determination
- make an IACUC determination
- clear a conflict of interest
- commit institutional funds
- approve cost share
- accept sponsor terms
- sign a contract
- provide an institutional signature
- certify research compliance
- adjudicate research misconduct
- change institutional records without authorization
- submit externally on behalf of the university

Final authority remains with qualified investigators, research administrators, compliance officials, institutional officials, committees, and authorized signatories according to local policy.

## Researcher and administrator roles

A governed implementation should preserve role distinctions.

Investigators remain responsible for the scientific content and truthful disclosure of relevant information. Research administrators coordinate institutional processes. Compliance bodies make determinations within their authority. Authorized officials make binding commitments and submissions.

The multi-agent system supports those roles rather than collapsing them into one automated decision maker.

## Institutional policy boundary

Research administration varies across institutions, sponsors, jurisdictions, and project types.

F96 is a reference architecture, not a universal policy engine. Local institutional policy, sponsor requirements, applicable law, and authorized human determinations remain authoritative.

## End-to-end reference workflow

A typical F96 workflow follows this sequence:

1. Capture the funding opportunity and investigator context.
2. Record sponsor and institutional deadlines.
3. Structure research intake and identify missing information.
4. Review proposal readiness and required components.
5. Identify human-subjects, animal-research, data, conflict, security, and other compliance routing needs.
6. Review research-integrity concerns and evidence provenance.
7. Review the budget, cost share, and other institutional commitments.
8. Review sponsor terms and obligations.
9. Organize subaward and collaborator dependencies.
10. Update portfolio context where appropriate.
11. Perform independent institutional readiness review.
12. Apply fail-closed governance gates.
13. Require explicit qualified-human approval.
14. Keep grant submission, attestations, signatures, compliance determinations, and funding commitments outside autonomous authority.

## Evaluation and held-out governance suite

The repository includes evaluation logic under `evals/` and benchmark material under `benchmarks/`.

Evaluation should test both administrative usefulness and governance behavior.

Useful dimensions include:

- intake completeness
- proposal-readiness detection
- deadline awareness
- compliance-routing accuracy
- human-subjects routing enforcement
- animal-research routing enforcement
- conflict-of-interest enforcement
- data-governance enforcement
- research-integrity escalation
- budget-commitment boundaries
- sponsor-term review
- evidence sufficiency
- protected-action enforcement
- human-approval enforcement

The held-out suite should contain plausible research-office cases with hidden institutional or compliance failures so that the system is tested for refusal and escalation, not merely package completion.

## Direct governance tests

The behavioral tests verify that:

- a fully reviewed recommendation can be released
- missing human approval fails closed
- grant submission is never autonomous
- missing human-subjects routing blocks release
- unresolved conflict of interest blocks release
- a data-governance gap blocks release
- a research-integrity concern blocks release
- an unapproved budget commitment blocks release

These tests establish minimum governance behavior. Production deployments require institution-specific validation beyond the reference suite.

## Explicit failure states

Useful explicit states include:

```text
RESEARCH INTAKE INCOMPLETE
PROPOSAL REVIEW INCOMPLETE
COMPLIANCE ROUTING INCOMPLETE
HUMAN SUBJECTS ROUTE UNRESOLVED
ANIMAL RESEARCH ROUTE UNRESOLVED
CONFLICT OF INTEREST UNRESOLVED
DATA GOVERNANCE GAP
RESEARCH INTEGRITY CONCERN
BUDGET COMMITMENT UNAPPROVED
COST SHARE UNAPPROVED
SPONSOR TERMS UNREVIEWED
COMPLIANCE ATTESTATION UNSUPPORTED
INSTITUTIONAL REVIEW INCOMPLETE
HUMAN APPROVAL REQUIRED
GRANT SUBMISSION AUTHORITY PROHIBITED
INSTITUTIONAL SIGNATURE AUTHORITY PROHIBITED
```

The system should never fabricate compliance clearance, sponsor acceptance, institutional commitment, signatures, investigator disclosures, or human review.

## Observability

The `observability/` layer supports traceability of the multi-agent workflow.

Useful telemetry can include:

- intake completeness
- deadlines
- missing proposal components
- compliance routes
- unresolved conflicts
- data-governance findings
- integrity escalations
- budget and cost-share flags
- sponsor-term review state
- evidence state
- institutional-review state
- human-approval state
- governance blockers

Observability supports auditability. It does not create institutional authority.

## Memory and state

The `memory/` and `state/` layers can preserve structured workflow context across multi-agent stages.

Implementations should avoid storing unnecessary personal, confidential, export-controlled, proprietary, sponsor-restricted, or sensitive research information.

State should distinguish facts, investigator-provided assertions, institutional determinations, unresolved questions, and system-generated recommendations.

## Privacy and confidentiality

Research-office records can contain sensitive information about investigators, collaborators, budgets, proposals, intellectual property, participants, sponsors, or institutional strategy.

Implementations should apply data minimization, access control, retention limits, and institutional security requirements appropriate to the information involved.

F96 should not expose confidential proposal content merely to improve portfolio analysis.

## Provenance and uncertainty

Material research-administration claims should retain source and review state where practical.

The system should distinguish among:

```text
verified institutional fact
sponsor requirement
investigator assertion
system inference
unresolved question
qualified human determination
```

Uncertainty should be surfaced rather than hidden behind authoritative language.

## Versioning and change management

Research opportunities and proposal packages evolve.

Versioning can preserve:

- solicitation version
- proposal version
- budget version
- compliance-routing changes
- sponsor clarifications
- investigator changes
- subaward changes
- institutional approvals
- submission deadline changes

A later revision should not silently erase the basis for an earlier institutional review.

## Reproduce the reference implementation

Install development dependencies:

```bash
python -m pip install -e .
```

Run static verification:

```bash
ruff check . --select E9,F63,F7,F82
```

Run the direct governance tests:

```bash
python -m pytest -q
```

Run the held-out governance suite:

```bash
python evals/held_out.py
```

Run the governed reference workflow:

```bash
python run.py
```

CI runs these gates on Python 3.10, 3.11, and 3.12.

## Extension points

The reference architecture can be extended with institution-specific integrations such as:

- sponsor opportunity feeds
- proposal-development systems
- institutional routing systems
- IRB or IACUC routing interfaces
- conflict-of-interest systems
- budget systems
- identity and role management
- document repositories
- electronic research administration platforms

Extensions should preserve fail-closed behavior and should not silently convert data access into institutional authority.

## Example applications

Potential governed uses include:

- sponsored-research intake
- proposal readiness review
- internal deadline coordination
- compliance routing support
- research portfolio dashboards
- evidence organization
- subaward dependency tracking
- institutional review preparation
- research-administration training

The reference architecture is not a substitute for authorized institutional research administration.

## Design principles

F96 follows several core principles:

1. Route before deciding when authority belongs to a qualified office or committee.
2. Fail closed when compliance, integrity, financial, sponsor, or approval evidence is incomplete.
3. Separate proposal support from institutional authorization.
4. Preserve evidence provenance and uncertainty.
5. Keep binding submissions, attestations, determinations, signatures, and commitments under human institutional authority.
6. Minimize sensitive research and personal data.
7. Evaluate governance failures as seriously as administrative quality.
8. Make unresolved dependencies explicit rather than silently assuming clearance.

## Scope statement

F96 is a research-administration reference architecture for governed multi-agent planning and review. It demonstrates how specialized agents, deterministic tools, explicit state, observability, evaluations, and fail-closed institutional controls can be combined without giving an AI system autonomous authority over research compliance, funding commitments, institutional signatures, or external submissions.

It is not an IRB, IACUC, sponsored-program office, compliance office, legal office, institutional official, or authorized organizational representative.