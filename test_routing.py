
from app.agents.routing_agent import (
    route_lead,
    validate_transition
)
from app.agents.scoring_agent import ScoringResult
from app.agents.qualification_agent import QualificationOutput


qualification = QualificationOutput(
    need="AI workflow automation",
    budget="75000",
    timeline="2 weeks",
    decision_maker="founder",
    contact_details="founder@example.com",
    sensitive_case=False
)

scoring = ScoringResult(
    score="Hot",
    points=90,
    reason="Strong buying signals identified.",
    confidence=0.9,
    signals=["Budget", "Timeline", "Decision-maker"]
)

result = route_lead(scoring, qualification)

print("\n===== LEAD ROUTING =====")
print("Owner:", result.owner)
print("Next action:", result.next_action)
print("New status:", result.status)
print("Reason:", result.reason)

validate_transition("Hot", "Consultation Pending")
print("\nStatus transition test passed!")
