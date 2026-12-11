# English Analyzer

English Analyzer is a full-stack natural language processing project that identifies grammatical patterns in English text and estimates its CEFR level. It combines rule-based analysis with a pretrained language model and returns both results in a single API response.

## What it does

- Classifies input as a word, phrase, or sentence using token count and the presence of a subject and verb. Inputs that do not match these rules are labeled `unknown`.
- Detects four grammar patterns using spaCy part-of-speech tags and dependency relationships: present continuous, present perfect, passive voice, and past simple.
- Estimates a CEFR level from A1 to C2 using a pretrained BERT classifier and returns the model's confidence score.
- Displays the analysis as JSON in a React interface, including the token count and subject and verb flags.

## How it works

The React and Vite frontend sends the input to FastAPI's `POST /analyze` endpoint. The backend uses spaCy's `en_core_web_sm` model for parsing and grammar detection, and Hugging Face Transformers with PyTorch to run [`AbdulSami/bert-base-cased-cefr`](https://huggingface.co/AbdulSami/bert-base-cased-cefr). The CEFR prediction applies to the submitted text. The grammar rules cover the four patterns listed above.

## Run locally

The commands below are for Windows PowerShell. Use Python 3.13 and Node.js 22.12 or later in the 22.x series.

### Backend

From the repository root, create a virtual environment and install the dependencies, including the spaCy English model.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the API on port 8000.

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend --port 8000
```

### Frontend

Open a second PowerShell terminal in the repository root.

```powershell
cd frontend\ea-frontend
npm.cmd ci
npm.cmd run dev
```

Open the URL Vite prints, usually [localhost:5173](http://localhost:5173). Try entering `She has finished her homework.` and clicking **Analyze**. The first request may take longer while the BERT model downloads from Hugging Face.

## API example

With the backend running, use the [interactive API docs](http://127.0.0.1:8000/docs) or send a request from PowerShell.

```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/analyze' `
  -Method Post `
  -ContentType 'application/json' `
  -Body '{"text":"She has finished her homework."}' |
  ConvertTo-Json -Depth 4
```

The response includes `original_text`, `structureType`, `grammarPatterns`, `cefr` (level and confidence), and `details` (token count and subject and verb flags).

## Project layout

| Path | Role |
| --- | --- |
| [`backend/main.py`](backend/main.py) | FastAPI routes and analysis pipeline |
| [`backend/nlp/`](backend/nlp/) | spaCy parsing, structure classification, grammar rules, and BERT inference |
| [`frontend/ea-frontend/`](frontend/ea-frontend/) | React interface and Vite setup |
| [`requirements.txt`](requirements.txt) | Python dependencies and spaCy model |
