
from types import SimpleNamespace

from app.agents.followup_agent import generate_followup


test_lead = SimpleNamespace(
    id="test-lead-001",
    name="Test Customer",
    need="AI chatbot for business",
    timeline=None,
    score="Warm",
    status="Follow-up Pending"
)

result = generate_followup(test_lead)

print("\n===== FOLLOW-UP AGENT =====")
print("Recipient:", result.recipient_name)
print("Reason:", result.reason)
print("Status:", result.status)
print("\nGenerated Message:\n")
print(result.message)

assert result.status == "Generated - Not Sent"
assert "timeline" in result.message.lower()

print("\nFollow-up agent test passed!")
