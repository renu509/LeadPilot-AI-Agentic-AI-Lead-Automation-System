
from app.agents.qualification_agent import qualify_lead
from app.agents.scoring_agent import score_lead

message = """
We are a startup in Bangalore.
I am the founder.
We need an AI customer support chatbot.
Our budget is 75000 INR.
We want to implement it within 2 weeks.
My email is founder@example.com.
"""

qualification = qualify_lead(
    message=message,
    source="website"
)

result = score_lead(qualification)

print("\n===== LEAD SCORING =====")
print("Category:", result.score)
print("Points:", result.points)
print("Reason:", result.reason)
print("Confidence:", result.confidence)
print("Signals:", result.signals)
