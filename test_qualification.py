
from app.agents.qualification_agent import (
    qualify_lead,
    QualificationOutput
)


message = """
We are a startup in Bangalore.
I am the founder.

We need an AI customer support chatbot.
Our budget is 75000 INR.
We want to implement it within 2 weeks.
My email is founder@example.com.
"""

result = qualify_lead(
    message=message,
    source="website"
)

print("\n===== LEAD QUALIFICATION =====")

print(result.model_dump_json(indent=4))

assert isinstance(result, QualificationOutput)
assert result.need is not None
assert result.budget is not None
assert result.timeline is not None

print("\nQualification test passed!")
