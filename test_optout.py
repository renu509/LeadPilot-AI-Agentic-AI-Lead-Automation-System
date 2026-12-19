
from types import SimpleNamespace

from app.agents.followup_agent import (
    has_opted_out,
    generate_followup
)


# Test 1: Normal customer message
normal_message = (
    "I am interested in an AI chatbot "
    "for my business."
)

assert has_opted_out(normal_message) is False
print("PASS: Normal message is allowed.")


# Test 2: Explicit unsubscribe request
unsubscribe_message = (
    "I am no longer interested. Please unsubscribe me."
)

assert has_opted_out(unsubscribe_message) is True
print("PASS: Unsubscribe request detected.")


# Test 3: Stop request
stop_message = "Please stop contacting me."

assert has_opted_out(stop_message) is True
print("PASS: Stop request detected.")


# Test 4: Follow-up generation is blocked
opted_out_lead = SimpleNamespace(
    id="test-optout-001",
    name="Test Customer",
    message="Please do not contact me again.",
    need="AI chatbot",
    timeline="2 weeks",
    score="Warm",
    status="Follow-up Pending"
)

try:
    generate_followup(opted_out_lead)
    raise AssertionError("Opt-out protection failed!")

except ValueError as error:
    assert "no further communication" in str(error)
    print("PASS: Follow-up generation blocked.")


print("\nAll opt-out tests passed!")
