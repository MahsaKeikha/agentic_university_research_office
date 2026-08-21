from AGENTS.research_intake_agent import run as a
from AGENTS.proposal_support_agent import run as b
from AGENTS.compliance_routing_agent import run as c
from AGENTS.portfolio_analyst_agent import run as d
from AGENTS.institutional_review_agent import run as e
def orchestrate(context): return [a(context),b(context),c(context),d(context),e(context)]
