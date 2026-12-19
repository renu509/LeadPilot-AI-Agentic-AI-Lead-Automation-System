
# LeadPilot AI – Agentic Lead Automation System

An AI-powered lead management system that captures, qualifies, scores, routes, and generates follow-ups for business enquiries.

## Project Overview

LeadPilot AI automates the initial lead management workflow using Python, FastAPI, Gemini AI, and SQLite.

It accepts leads from website and Instagram-style webhooks, extracts relevant business information, evaluates buying intent, and routes leads to the appropriate team.

## Features

- Website and Instagram-style lead capture
- Common lead data normalization
- Gemini-powered lead information extraction
- Structured qualification output
- Hot, Warm, Cold and Human Review classification
- Rule-based lead scoring
- Automated lead routing
- SQLite CRM storage
- Lead activity history and status tracking
- Duplicate webhook event protection
- Follow-up message generation
- Maximum three generated follow-ups per lead
- Basic opt-out detection
- Follow-up generation safety checks
- REST API with FastAPI

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| AI extraction | Google Gemini API |
| Validation | Pydantic |
| Database | SQLite |
| ORM | SQLAlchemy |
| Evaluation | scikit-learn |
| API testing | FastAPI TestClient / PowerShell |

## Architecture

```text
Website / Instagram
        |
        v
   FastAPI Webhooks
        |
        v
 Lead Normalization
        |
        v
 Gemini Qualification
        |
        v
  Lead Scoring Agent
        |
        v
  Routing Agent
        |
        v
     SQLite CRM
        |
        v
 Follow-up Generation
        |
        v
 Activity History
```

## Lead Classification

The scoring agent uses a rule-based scoring rubric based on:

- Available budget
- Project timeline
- Decision-making authority
- Business requirement
- Contact information
- Missing critical information

Leads are classified as:

- Hot: Strong buying signals
- Warm: Some buying signals
- Cold: Weak or no immediate buying intent
- Human Review: Sensitive cases, low confidence, or insufficient critical information

The score is a heuristic decision score, not a probability of conversion.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Health check |
| POST | `/webhook/website` | Capture website leads |
| POST | `/webhook/instagram` | Capture Instagram leads |
| POST | `/leads/{lead_id}/qualify` | Qualify, score and route |
| POST | `/leads/{lead_id}/follow-up` | Generate a follow-up |
| GET | `/leads/{lead_id}` | Retrieve lead and activity history |

Interactive API documentation is available at `/docs`.

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd LeadPilot-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy pydantic email-validator google-genai scikit-learn python-dotenv
```

### 4. Configure environment variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never commit your API key.

### 5. Start the application

```bash
uvicorn app.main:app --reload
```

Open:

`http://127.0.0.1:8000/docs`

## Evaluation

The project includes 30 synthetic lead test cases covering:

- Hot leads
- Warm leads
- Cold leads
- Ambiguous enquiries
- Duplicate submissions
- Sensitive enquiries
- Adversarial messages
- Noisy messages

Current evaluation results:

| Metric | Result |
|---|---:|
| Total test cases | 30 |
| Successfully evaluated | 27 |
| Failed API cases | 0 |
| Duplicate cases separately tested | 0 |
| Accuracy on evaluated cases | 62.96% |

Three duplicate cases were excluded because database-level duplicate evaluation has not yet been implemented in the evaluation script.

The report is available at:

`evaluation/evaluation_report.json`

Run the evaluation using:

```bash
python evaluation/run_evaluation.py
```

These results are from a synthetic test dataset and should not be interpreted as real-world conversion performance.

## Safety and Limitations

- Follow-up messages are generated only; no real emails or WhatsApp messages are sent.
- Follow-up generation is limited to three attempts per lead.
- Basic opt-out phrase detection is implemented against the original lead message.
- Persistent opt-out management and customer reply ingestion are not implemented.
- Duplicate webhook protection currently checks repeated events from the same source.
- Cross-source person-level deduplication is not implemented.
- Calendar booking and actual CRM integrations are not implemented.
- The evaluation does not yet compare multiple prompt versions or models.

## Project Structure

```text
LeadPilot-AI/
│
├── app/
│   ├── agents/
│   │   ├── qualification_agent.py
│   │   ├── scoring_agent.py
│   │   ├── routing_agent.py
│   │   └── followup_agent.py
│   │
│   ├── database/
│   │   ├── db.py
│   │   └── models.py
│   │
│   ├── services/
│   │   └── normalization.py
│   │
│   ├── prompts/
│   ├── schemas.py
│   └── main.py
│
├── evaluation/
│   ├── test_leads.json
│   ├── run_evaluation.py
│   └── evaluation_report.json
│
├── tests/
├── dashboard/
├── docs/
├── .env
├── .gitignore
└── README.md
```

## Future Improvements

- Cross-platform lead deduplication
- Persistent opt-out management
- Real CRM and messaging integrations
- Retry queues and delivery monitoring
- Improved evaluation and prompt comparisons
- Streamlit analytics dashboard

## AI Development Disclosure

AI coding assistants were used during development for guidance, debugging, and code assistance. The implementation was tested and refined during development.
