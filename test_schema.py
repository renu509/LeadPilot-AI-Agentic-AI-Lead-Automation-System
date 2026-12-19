
from app.schemas import InstagramLead, WebsiteLead
from app.services.normalization import (
    normalize_instagram,
    normalize_website
)


def test_instagram_normalization():
    lead = InstagramLead(
        username="test_business",
        message="I need an AI chatbot for my company",
        email="test@example.com",
        message_id="IG001"
    )

    result = normalize_instagram(lead)

    assert result.source == "instagram"
    assert result.source_event_id == "IG001"


def test_website_normalization():
    lead = WebsiteLead(
        name="Rahul",
        email="rahul@example.com",
        message="Need an automation solution",
        submission_id="WEB001"
    )

    result = normalize_website(lead)

    assert result.source == "website"
    assert result.name == "Rahul"


if __name__ == "__main__":
    test_instagram_normalization()
    test_website_normalization()
    print("All schema tests passed!")
