# Financial Document Analyzer

FastAPI + CrewAI service for analyzing uploaded financial PDFs and returning structured investment insights.

## What I Fixed

### Deterministic Bugs
1. `llm = llm` crash in `agents.py`:
- Replaced with a real model config (`MODEL` env var, default `gpt-4o-mini`).

2. Invalid agent argument:
- `tool=[...]` changed by removing broken tool wiring entirely for this flow.

3. Broken PDF parsing:
- Replaced undefined `Pdf(...)` loader with `pypdf.PdfReader` in `tools.py`.

4. Task/function name collision:
- Route function `analyze_financial_document` shadowed imported task object and broke crew task execution.
- Renamed route handler and task variable (`analysis_task`).

5. Crew kickoff inputs bug:
- Changed to `crew.kickoff(inputs={...})` and now pass both `query` and `document_text`.

6. Uploaded file not used by analysis:
- Added real document extraction from uploaded PDF before Crew execution.

7. Async blocking:
- Crew execution now runs in `asyncio.to_thread(...)` to avoid blocking FastAPI event loop.

8. API validation gaps:
- Added PDF extension check, empty-file check, and clean HTTP error handling.

9. Dependency issues:
- Fixed install docs typo (`requirements.txt`).
- Added required runtime deps: `pypdf`, `python-multipart`, `uvicorn`.

### Inefficient / Unsafe Prompts
1. Removed hallucination-heavy prompt text that encouraged made-up facts and URLs.
2. Replaced with a constrained, evidence-based task prompt:
- Use only provided document content.
- Explicitly state missing information.
- Return predictable sections for downstream consumption.
3. Updated agent goal/backstory to focus on factual consistency and risk transparency.

## Project Structure

- `main.py`: FastAPI app and `/analyze` endpoint
- `agents.py`: CrewAI agent definition
- `task.py`: CrewAI task definition
- `tools.py`: PDF text extraction utility
- `data/`: sample files / temporary uploads

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Set environment variables in `.env`:
```env
OPENAI_API_KEY=your_api_key_here
MODEL=gpt-4o-mini
```

## Run

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Windows PowerShell alternative:

```powershell
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Health check:
- `GET /`

## Usage

Analyze a PDF:

```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -F "file=@data/TSLA-Q2-2025-Update.pdf" \
  -F "query=Summarize liquidity, profitability, and key risks."
```

Windows PowerShell:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/analyze" `
  -F "file=@data/TSLA-Q2-2025-Update.pdf" `
  -F "query=Summarize liquidity, profitability, and top risks"
```

## API Documentation

### `GET /`
Returns service status.

Response:
```json
{
  "message": "Financial Document Analyzer API is running"
}
```

### `POST /analyze`
Analyzes an uploaded financial PDF against a user query.

Form fields:
- `file` (required): PDF file
- `query` (optional): analysis question

Success response:
```json
{
  "status": "success",
  "query": "Summarize liquidity, profitability, and key risks.",
  "analysis": "....",
  "file_processed": "TSLA-Q2-2025-Update.pdf"
}
```

Common error responses:
- `400`: non-PDF file or empty upload
- `500`: parsing or model execution failure

## Notes

- Current implementation is single-request synchronous analysis wrapped in a thread for FastAPI compatibility.
- Queue workers and DB persistence are not yet implemented; they can be added as an enhancement layer on top of this stable baseline.
- If you see `RateLimitError ... exceeded your current quota`, the code is working but the LLM API key has insufficient billing/quota.

## Submission To GitHub

1. Create an empty GitHub repository (no README/license) from your account.
2. From this project folder, run:

```bash
git add .
git commit -m "Fix CrewAI financial analyzer bugs and prompt quality"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

3. Submit the repository URL.
