# Local Study Assistant

A small full-stack demonstration of a Python application that runs a language model locally. A user submits study text; FastAPI validates it, calls Ollama, validates the returned JSON, stores a successful result in SQLite, and returns a summary and key points to the browser.

**Status:** source code and automated tests are prepared. The real model flow, test results, screenshots, runtime measurements, and exact compatibility with the chosen computer must be verified by running the project. No benchmark or output in this repository is claimed as a measurement from this application.

## Architecture

```mermaid
flowchart LR
    Browser[Browser UI] --> API[FastAPI validation]
    API --> Service[Summary service]
    Service --> Ollama[Ollama local runtime]
    Ollama --> Validate[Validate model JSON]
    Validate --> DB[(SQLite history)]
    DB --> API
    API --> Browser
```

## Requirements

- Python 3.11 or newer.
- Ollama installed and running locally.
- A model that fits the computer's available memory. The example uses `llama3.2:3b`; check its model card and licence before use. Model download size is not the same as total runtime memory.
- Internet access is needed for the initial Python package and model downloads. Summarization requests go to the local Ollama service by default.

## Setup and run

From a clean checkout, open a terminal in this directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
ollama pull llama3.2:3b
ollama serve
```

Keep `ollama serve` running. In another terminal, activate the same virtual environment and start the web app:

```bash
source .venv/bin/activate
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000>. Interactive API documentation is at <http://127.0.0.1:8000/docs>. Ollama defaults to <http://localhost:11434>. **Verify these addresses and commands against the installed versions and chosen OS before recording.** On Windows, activate with `.venv\\Scripts\\activate` and copy `.env.example` to `.env` using Explorer or PowerShell.

### Configuration

Settings are read from `.env` or environment variables. `.env.example` contains safe defaults, no credentials, and can be copied to `.env`.

| Setting | Default | Purpose |
|---|---|---|
| `DATABASE_PATH` | `./study_assistant.db` | SQLite file location |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Local Ollama endpoint |
| `OLLAMA_MODEL` | `llama3.2:3b` | Installed model tag |
| `OLLAMA_TIMEOUT_SECONDS` | `120` | Maximum wait for model response |
| `MAX_INPUT_CHARS` | `20000` | Input size cap |

## API

### Create a summary

```bash
curl -X POST http://127.0.0.1:8000/api/summaries \\
  -H 'Content-Type: application/json' \\
  -d '{"text":"Paste at least 30 characters of study material here. This text is a short example for the API."}'
```

Successful response (`201`) includes `id`, `summary`, `key_points`, `model`, and `created_at`.

### View recent history

```bash
curl 'http://127.0.0.1:8000/api/summaries?limit=10'
```

`GET /api/health` reports API readiness and the configured model tag. It does not run inference and therefore does not prove that Ollama can answer.

| Situation | HTTP status | API message |
|---|---:|---|
| Missing, short, or malformed input | 422 | FastAPI/Pydantic validation detail |
| Runtime is stopped, or model is unavailable | 503 | Local model runtime is unavailable or model is not loaded |
| Model request exceeds timeout | 504 | The model took too long to respond |
| Returned JSON fails schema validation | 502 | The model returned an invalid response |

Logs record only error categories. They do not include submitted study text. SQLite stores source text to support the requested history; treat the database file as private user data and do not commit it.

## SQLite schema and examples

The app creates the schema automatically:

```sql
CREATE TABLE summaries (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  source_text TEXT NOT NULL,
  summary TEXT NOT NULL,
  key_points_json TEXT NOT NULL,
  model_tag TEXT NOT NULL,
  created_at TEXT NOT NULL
);
```

Example queries for inspection (the application itself inserts with parameterized SQL):

```sql
INSERT INTO summaries (source_text, summary, key_points_json, model_tag, created_at)
VALUES ('Example source text', 'Example summary', '["point one","point two","point three"]', 'llama3.2:3b', '2026-12-07T12:00:00+00:00');

SELECT id, summary, model_tag, created_at FROM summaries ORDER BY id DESC LIMIT 10;

DELETE FROM summaries WHERE id = 1;
```

## Automated and manual checks

Automated tests use a deterministic fake provider and a temporary SQLite database. They check service persistence, API request validation, history retrieval, response shape and error propagation. They do **not** measure model quality, latency, or real Ollama connectivity.

```bash
pytest -q
```

For a separate manual real-model check: start Ollama, verify the selected model is installed with `ollama list`, start the app, submit a representative study passage in the browser, inspect the generated summary and key points, then refresh history. Record actual model tag, hardware/OS, input size, wall-clock response time, and any issues before adding numerical results to the presentation. Mark any not-yet-run value `[MEASURE DURING DEMO]`.

## Limitations and privacy

- A local model can still produce omissions or unsupported claims. Compare generated content with the source.
- Local inference requires memory, compute, model downloads, updates, and licence review.
- The history stores original text and has no authentication, deletion UI, retention policy, or encryption. This is a classroom prototype; use only non-sensitive study examples.
- This demo intentionally does not include RAG, agents, a vector database, fine-tuning, or model training.
- Ollama's JSON mode asks for structured output; Pydantic still validates the returned structure. Invalid output fails with 502 and is not saved.

## Team and assignment links

- Daniil Krylou — student ID 72119 — contribution: [CONFIRM WITH TEAM]
- Dmitrii Chkhartyshvili — student ID 73875 — contribution: [CONFIRM WITH TEAM]
- Topics: A16 and A20 [CONFIRM ALLOCATION]
- GitHub repository: [ADD LINK]
- YouTube recording (unlisted is acceptable): [ADD LINK]
- Editable PowerPoint: [ADD LINK]

Add the same required submission links and final contribution details to each student's repository README. Each student submits their own repository URL, the shared recording URL, and the direct editable PPTX URL in Platon. Keep both student IDs on the title slide, visible in the recording, and in each README.

## References

- [FastAPI documentation](https://fastapi.tiangolo.com/)
- [Pydantic documentation](https://docs.pydantic.dev/)
- [Ollama API documentation](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [Ollama model library](https://ollama.com/library)
- [Python `sqlite3` documentation](https://docs.python.org/3/library/sqlite3.html)
- [llama.cpp llama-bench documentation](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
