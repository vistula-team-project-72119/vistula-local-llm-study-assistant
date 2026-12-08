# Building LLM-Powered Applications in Python + Running AI Models Locally

**Course:** Team Project – IT  
**Track:** Advanced  
**Topic IDs:** A16 — Building LLM-Powered Applications in Python; A20 — Running AI Models Locally  
**Planned presentation length:** 120 minutes

> **Status:** The presentation and a local study-assistant source prototype have been prepared. The app, tests, and real-model inference still need to be run and verified from a clean GitHub checkout. This README does not claim successful test results, measured performance, or verified model output.

## Authors and contributions

- **Daniil Krylou — student ID 72119** — contribution: [CONFIRM WITH TEAM; state work actually completed]. GitHub team page: <https://github.com/vistula-team-project-72119>
- **Dmitrii Chkhartyshvili — student ID 73875** — contribution: [CONFIRM WITH TEAM; state work actually completed]. GitHub team page: <https://github.com/vistula-team-project-73875>

Confirm the individual contributions with both authors. Do not infer them from the presenter split or Git history.

## Submission links

- **Repository for student 72119:** <https://github.com/vistula-team-project-72119/vistula-local-llm-study-assistant>
- **Repository for student 73875:** [ADD SECOND COMPLETE REPOSITORY URL]
- **Shared YouTube recording:** <https://youtu.be/Wi27jzq0Cpk>
- **Editable PowerPoint (.pptx):** [Download the editable presentation](presentation.pptx)
- **Presentation preview in ChatGPT Spaces:** <https://chatgpt.com/space/page_1b48eb656cd48191928cf29579d480ff>
- **Optional PDF:** [ADD LINK IF CREATED]

The Spaces link is a preview and does not replace the editable `.pptx` required for submission. Each student submits their own complete repository URL, the shared video URL, and the direct PPTX URL in Platon. Both student IDs must appear on the title slide, in the video, and in each README. Confirm that the lecturer can access all submitted links. Check that the YouTube link works for the intended audience; unlisted visibility is acceptable.

## Learning objectives

Viewers should be able to:

- Explain how an LLM generates text and how an application sends system and user messages.
- Describe prompting, model settings, context limits, and structured-response validation.
- Trace a request through a Python REST API to a local model runtime and back to the browser.
- Compare local inference with a hosted LLM API across privacy, cost, latency, availability, hardware, and maintenance.
- Explain why the exact licence for an open-weight model must be checked.
- Distinguish mock-based automated tests from a real-model manual check.

## Contents and planned timestamps

The slide timings total 120 minutes. Update timestamps to match the final recording.

| Section | Slides | Planned time |
|---|---:|---:|
| Introduction and learning objectives | 1–3 | 00:00–10:00 |
| LLM and local-inference theory | 4–12 | 10:00–40:00 |
| Architecture and design choices | 13–18 | 40:00–60:00 |
| Code walkthrough and working demonstration | 19–26 | 60:00–95:00 |
| Testing, deployment, and troubleshooting | 27–30 | 95:00–110:00 |
| Summary, questions, and references | 31–33 | 110:00–120:00 |

## Application overview

The practical example is a local study-material assistant. A user submits study text; the app asks a local language model for a concise summary and key points, validates the response, displays it in a browser, and stores successful requests and responses in SQLite history.

**Proposed stack:** Python 3.11+, FastAPI, Pydantic, Ollama, HTML/CSS/JavaScript, and SQLite. The prepared source uses model tag `llama3.2:3b`; confirm the exact tag, model card, licence, hardware fit, and runtime compatibility before the demo.

The prototype does not train or fine-tune models and does not include RAG, agents, or a vector database. Schema validation checks response structure; it does not prove factual accuracy. The app has no authentication, encryption, or deletion interface. Use only synthetic, non-sensitive study text and never commit a database containing real user data.

## Repository structure

Adjust paths to match the files actually uploaded.

```text
vistula-local-llm-study-assistant/
├── README.md
├── presentation.pptx                 # Editable slides with speaker notes
├── presentation.pdf                  # Optional
├── doc/
│   ├── architecture.png
│   └── screenshots/                  # Capture real execution only
└── examples/
    └── local-study-assistant/
        ├── README.md
        ├── requirements.txt
        ├── schema.sql
        ├── .env.example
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

Do not commit `.env`, secrets, model weights, private study material, or a SQLite database containing real user data.

## Prerequisites and setup

The following instructions match the prepared local source layout. Verify the complete procedure from a clean clone before submission. **Clean-checkout verification:** [VERIFY DURING IMPLEMENTATION].

Requirements: Python 3.11 or newer; Ollama installed and running; a model that fits the demo computer's memory; and internet access for initial Python package and model downloads.

From `examples/local-study-assistant`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
ollama pull llama3.2:3b
```

On Windows, activate with `.venv\\Scripts\\activate` and copy `.env.example` to `.env` using Explorer or PowerShell. If Ollama is not already running as a service, start `ollama serve` in a separate terminal.

Start the API from the same directory:

```bash
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000> for the frontend and <http://127.0.0.1:8000/docs> for API documentation. Ollama's default local address is <http://localhost:11434>. Verify ports, commands, software versions, and model compatibility on the actual demo machine.

### Configuration

The prepared `.env.example` contains non-secret defaults:

| Setting | Default | Purpose |
|---|---|---|
| `APP_NAME` | `Local Study Assistant` | API title |
| `DATABASE_PATH` | `./study_assistant.db` | SQLite file location |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Runtime address |
| `OLLAMA_MODEL` | `llama3.2:3b` | Installed model tag |
| `OLLAMA_TIMEOUT_SECONDS` | `120` | Maximum model wait |
| `MAX_INPUT_CHARS` | `20000` | Input size cap |

Keep `.env` local and ignored by Git. Direct Python dependency pins are recorded in `requirements.txt`; record the Ollama and model versions after checking the demo setup.

## API overview

These routes are in the prepared source; compare them with the final uploaded code before publishing results.

### Create a summary

`POST /api/summaries` accepts a JSON `text` field and returns HTTP `201` on success. The prepared source trims whitespace and accepts 30–20,000 characters.

```bash
curl -X POST http://127.0.0.1:8000/api/summaries \
  -H 'Content-Type: application/json' \
  -d '{"text":"This synthetic study passage is longer than thirty characters and is only an API example."}'
```

The successful response contains `id`, `summary`, `key_points`, `model`, and `created_at`. Add a sample response only after using the real local model; do not use mock output in the real-model demo.

### View saved history

`GET /api/summaries?limit=10` lists recent saved records. The prepared source allows limits from 1 to 100 and defaults to 20.

```bash
curl 'http://127.0.0.1:8000/api/summaries?limit=10'
```

`GET /api/health` reports API status and the configured model tag. It does not call the model and does not prove inference is available. The current source does not expose get-by-ID or delete API routes.

| Failure case | Prepared API behavior |
|---|---|
| Missing, too-short, too-long, or malformed request | HTTP 422 validation error |
| Runtime unavailable or model not loaded | HTTP 503 with a readable error |
| Model request exceeds timeout | HTTP 504 with a readable error |
| Model response fails schema validation | HTTP 502; invalid result is not saved |

Verify actual statuses during implementation. Logs record error categories without study text. SQLite stores the original source passage; treat the database as private.

## SQLite schema and examples

```sql
CREATE TABLE IF NOT EXISTS summaries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_text TEXT NOT NULL,
    summary TEXT NOT NULL,
    key_points_json TEXT NOT NULL,
    model_tag TEXT NOT NULL,
    created_at TEXT NOT NULL
);
```

Parameterized examples:

```sql
INSERT INTO summaries
    (source_text, summary, key_points_json, model_tag, created_at)
VALUES (?, ?, ?, ?, ?);

SELECT id, summary, model_tag, created_at
FROM summaries
ORDER BY id DESC
LIMIT ?;

DELETE FROM summaries WHERE id = ?;
```

`DELETE` is a SQL example only; the prepared API has no delete route. The app has no deletion UI or retention policy. Use synthetic text and decide how to clear the demo database.

## Testing and verification

The prepared automated tests use a fake provider and temporary SQLite database. They are intended to cover service behavior, API validation, history listing, response shape, and error mapping without downloading a model. From `examples/local-study-assistant`, run:

```bash
pytest -q
```

**Actual test result:** [ADD PASS/FAIL OUTPUT AFTER RUNNING]. No result is claimed here.

A separate manual check must use the real local runtime and selected model: confirm the model with `ollama list`, start the API, submit synthetic study text, inspect the real summary and key points, and check saved history. If measuring latency, record cold or warm method, model tag, input/output lengths, and hardware/OS. One sample does not establish a general quality score.

## Limitations and privacy

- The model may omit important information or produce unsupported claims; compare its output with the source.
- Local inference requires suitable memory and compute, model downloads, updates, and licence review.
- SQLite stores source text. There is no authentication, encryption, deletion UI, or retention policy; do not use sensitive data.
- `/api/health` reports configuration only; it is not an inference check.
- RAG, agents, a vector database, fine-tuning, and model training are outside this demo's scope.

## References

- FastAPI request bodies: <https://fastapi.tiangolo.com/tutorial/body/>
- FastAPI response models: <https://fastapi.tiangolo.com/tutorial/response-model/>
- Pydantic models: <https://docs.pydantic.dev/latest/concepts/models/>
- Ollama chat API: <https://docs.ollama.com/api/chat>
- Ollama model library: <https://ollama.com/library>
- Python asyncio tasks and timeouts: <https://docs.python.org/3/library/asyncio-task.html>
- Python SQLite interface: <https://docs.python.org/3/library/sqlite3.html>
- SQLite SQL language: <https://www.sqlite.org/lang.html>
- SQLite `SELECT`: <https://www.sqlite.org/lang_select.html>
- llama.cpp benchmark example used in the presentation: <https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md>
- Selected model card and licence: [ADD EXACT MODEL SOURCE AND LICENCE AFTER CONFIRMING THE MODEL]

## Final checklist

- [ ] Confirm topic IDs A16 and A20 and any required topic-allocation approval.
- [ ] Run the app from a clean clone and confirm setup instructions.
- [ ] Run automated tests; replace the test-result marker with actual output.
- [ ] Demonstrate inference with a real local model; mocks are for automated tests only.
- [ ] Capture actual app screenshots and architecture diagram; label static UI previews clearly.
- [ ] Add the editable PPTX with complete speaker notes and verify notes after export.
- [ ] Confirm the shared video opens for the lecturer; unlisted visibility is acceptable.
- [ ] Confirm both authors' contributions with the team.
- [ ] Add complete repository URLs, shared video URL, and direct PPTX URL to both READMEs.
- [ ] Include both student IDs on the title slide, in the video, and in each README.
- [ ] Each student submits their own repository URL, the shared video URL, and the direct editable PPTX URL in Platon.
