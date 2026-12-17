# Resume Analyzer

A small Streamlit app that compares a PDF resume with a job description and displays structured feedback using Google Gemini.

## Requirements

- Python
- A Google Gemini API key

## Setup

From the `resumeAnalyzer` directory, create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy the example environment file and add your Gemini settings:

```powershell
Copy-Item .env.example .env
```

Set these values in `.env`:

- `GEMINI_API_KEY`: your Gemini API key
- `GEMINI_MODEL`: the Gemini model to use
- `SYSTEM_PROMPT`: instructions for the model

## Run

```powershell
streamlit run main.py
```

Upload a PDF resume, paste the job description, and select **Analyze resume**. The report appears in the app.

## Notes

- Only PDF uploads are supported.
- Scanned/image-only PDFs may not yield extractable text.
- The resume text and job description are sent to the Gemini API for analysis. Avoid submitting documents you are not permitted to share with that service.
- Keep `.env` and personal resume files out of version control.
