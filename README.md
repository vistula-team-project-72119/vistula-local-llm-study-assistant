# Building LLM-Powered Applications in Python + Running AI Models Locally

**Course:** Team Project – IT  
**Track:** Advanced  
**Topics:** A16 — Building LLM-Powered Applications in Python; A20 — Running AI Models Locally  
**Presentation length:** 120 minutes  
**Language:** English

## Team

- **Daniil Krylou — student ID 72119:** presentation planning and slide preparation; visual design; repository setup and project documentation.
- **Dmitrii Chkhartyshvili — student ID 73875:** production of the shared presentation video.

## Submission materials

- **This repository:** [vistula-local-llm-study-assistant](https://github.com/vistula-team-project-72119/vistula-local-llm-study-assistant)
- **Recorded presentation:** [Watch on YouTube](https://youtu.be/Wi27jzq0Cpk)
- **Editable PowerPoint with speaker notes:** [Download presentation.pptx](presentation.pptx)
- **Presentation preview:** [Open the presentation in ChatGPT Spaces](https://chatgpt.com/space/page_1b48eb656cd48191928cf29579d480ff)

The YouTube recording is linked above. The lecturer can open it using that URL. The PowerPoint file in this repository is the editable submission copy.

## Presentation overview

The presentation introduces large language models, explains how Python applications communicate with local model runtimes, and follows a study assistant request through its application architecture. It compares local inference with hosted APIs and covers model configuration, context limits, structured output, quantization, licensing, privacy, error handling, testing, and operational trade-offs.

The deck contains 33 slides with speaker notes. The planned 120-minute structure is:

| Section | Slides | Duration |
|---|---:|---:|
| Introduction and learning objectives | 1–3 | 10 min |
| LLMs and local inference | 4–12 | 30 min |
| Application architecture and design | 13–18 | 20 min |
| Code walkthrough and demonstration | 19–26 | 35 min |
| Testing, deployment, and troubleshooting | 27–30 | 15 min |
| Conclusions, questions, and references | 31–33 | 10 min |
| **Total** | **1–33** | **120 min** |

## Learning objectives

After the presentation, viewers should be able to:

- Explain how an LLM generates a response and how an application sends system and user instructions.
- Describe prompting, model settings, context limits, and structured response validation.
- Trace a request through a Python REST API to a local model runtime and back to the browser.
- Compare local inference and hosted LLM APIs in terms of privacy, cost, latency, availability, hardware, and maintenance.
- Explain why an open-weight model still requires a licence review.
- Distinguish repeatable mock-based tests from a real-model demonstration.

## Demonstration application

The practical example is a local study-material assistant. A user submits study text; the application requests a concise summary and key points from a language model, validates the response, displays it in a browser, and stores the request and response in SQLite history.

**Technology stack:** Python, FastAPI, Pydantic, Ollama, HTML/CSS/JavaScript, and SQLite. The source prototype and its run instructions are in [`examples/local-study-assistant/`](examples/local-study-assistant/). The separate live-model implementation and demonstration are part of the later practical stage; this README does not claim measured performance or verified real-model output.

### Request flow

```mermaid
flowchart TD
    Browser[Browser] --> API[FastAPI endpoint]
    API --> Service[Application service]
    Service --> Runtime[Local model runtime]
    Runtime --> Validation[Response validation]
    Validation --> Service
    Service --> SQLite[(SQLite history)]
    SQLite --> API
    API --> Browser
```

The application focuses on one task: summarizing study text. It does not include retrieval-augmented generation, agents, a vector database, fine-tuning, or model training. Structured-output validation checks the response format; it does not guarantee factual accuracy. SQLite history stores source text, so the example should use non-sensitive material.

## Repository contents

```text
vistula-local-llm-study-assistant/
├── README.md
├── presentation.pptx
└── examples/
    └── local-study-assistant/
        ├── .env.example
        ├── requirements.txt
        ├── schema.sql
        ├── app/
        │   ├── main.py
        │   ├── config.py
        │   ├── database.py
        │   ├── errors.py
        │   ├── provider.py
        │   ├── schemas.py
        │   ├── service.py
        │   └── static/
        └── tests/
```

The `.env.example` contains non-secret defaults. Do not commit `.env`, credentials, model weights, private study material, or a database containing real user data.

### Run the source prototype

The application is a later practical deliverable. These commands document the included source; they do not claim that real-model inference has been demonstrated on every machine.

```bash
cd examples/local-study-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
ollama pull llama3.2:3b
ollama serve
```

In another terminal, from the same directory, start the API:

```bash
source .venv/bin/activate
uvicorn app.main:app --reload
```

The browser interface uses `http://127.0.0.1:8000`; API documentation uses `http://127.0.0.1:8000/docs`. `POST /api/summaries` creates and saves a summary, `GET /api/summaries?limit=10` lists recent history, and `GET /api/health` reports API configuration. Automated tests use a mock provider and can be run with `pytest -q`.

## References

- [FastAPI documentation](https://fastapi.tiangolo.com/)
- [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/)
- [Ollama chat API](https://docs.ollama.com/api/chat)
- [Ollama model library](https://ollama.com/library)
- [Python SQLite interface](https://docs.python.org/3/library/sqlite3.html)
- [SQLite SQL language](https://www.sqlite.org/lang.html)
- [llama.cpp benchmark documentation](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

## Platon submission

Each student submits their own repository URL, the shared YouTube recording URL, and the direct editable PowerPoint URL in Platon. Both student IDs are included above and on the presentation title slide. The lecturer can use the GitHub repository, recording, and presentation links above to review the materials.

AI tools assisted with research, drafting, speaker notes, visual preparation, and the example source code. The team is responsible for reviewing the submitted materials and demonstrating the application during the practical stage.
