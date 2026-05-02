# Verisigil AI Service

FastAPI service for Verisigil AI analysis. In local development it can run with the current mock analysis pipeline, and later the real logo detection, logo similarity, and fake/source detection models should be connected behind the same API contract.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- python-multipart

## Setup

```powershell
cd C:\Users\mjd\Desktop\verisigil-ai-service
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

If the existing `.venv` is already present, install dependencies into it:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Environment Variables

```env
AI_SERVICE_NAME=Verisigil AI Service
```

## Run Locally

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Or use the helper script:

```powershell
powershell -ExecutionPolicy Bypass -File .\start-ai-service.ps1
```

The service runs on `http://127.0.0.1:8000`.

## Important Endpoints

- `GET /health`
- `POST /ai/full-analysis`

`POST /ai/full-analysis` must receive `multipart/form-data` with field name `image`.

## Testing Steps

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
curl.exe -X POST -F "image=@C:\Users\mjd\Desktop\sss.jpg" http://127.0.0.1:8000/ai/full-analysis
```

## Current Limitations

- The current analysis pipeline contains mock logic for local development.
- Real model files are intentionally ignored by git.
- There is no automated AI service test suite yet.

## Future Improvements

- Connect the real models inside `services/analysis_pipeline.py`.
- Add unit tests for response normalization and model error handling.
- Add model configuration through environment variables.
- Add observability for model latency and failure rates.

See `AI_CONTRACT.md` before integrating real models.
