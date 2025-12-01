# Sentiment Analyzer (Flask + TextBlob)

This small Flask app analyzes user-entered text using TextBlob and classifies it as Positive, Negative, or Neutral. It also displays polarity and subjectivity scores.

## Setup (Windows PowerShell)

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Download TextBlob corpora (needed for some language features):

```powershell
python -m textblob.download_corpora
```

4. Run the app:

```powershell
$env:FLASK_APP = "app.py"
$env:FLASK_ENV = "development"
flask run
```

Open http://127.0.0.1:5000 in your browser.

## Files

- `app.py`: Flask application and sentiment logic
- `templates/index.html`: Input form
- `templates/result.html`: Result display
- `requirements.txt`: Python dependencies

## Notes

- Polarity ranges from -1 (negative) to 1 (positive). We treat polarity > 0.1 as Positive, < -0.1 as Negative, otherwise Neutral.
- Subjectivity ranges from 0 (objective) to 1 (subjective).

If you want, I can run the app here to verify it starts, or add a simple automated test. Which would you like next?
