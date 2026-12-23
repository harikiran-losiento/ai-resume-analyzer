# 📄 AI Resume Analyzer

Hi, I'm Hari Kiran Mannava 👋

I built this to understand how resume–job matching actually works under the hood: extract text from a resume PDF, pull out the technical skills it mentions, and score it against a job description with TF-IDF + cosine similarity, served as a small Flask REST API.

## ✨ Features
- 📥 Resume PDF text extraction (`pypdf`)
- 🔍 Skill extraction from a curated list (35 skills: AIML libraries, web/backend, databases, tools/cloud), matched on word boundaries (so "java" doesn't match inside "javascript", and "git" doesn't match inside "github"). Common aliases count too — "sklearn" → scikit-learn, "postgres" → PostgreSQL, "NodeJS" → Node.js — so different spellings in a resume and a job description still match
- 🎯 Missing-skill report: job skills asked for but not found in the resume
- 📊 TF-IDF vectorization + cosine similarity match score (0–100)
- 🌐 Flask REST API with input validation and clear error responses
- ✅ Unit tests for the core logic

## 🛠️ Tech stack
Python • Flask • scikit-learn (TF-IDF) • pypdf

## 🚀 Run it
```bash
pip install -r requirements.txt
python app.py
# server: http://127.0.0.1:5000
```

### `POST /analyze`
Form fields: `resume` (PDF file) and `job_description` (text).

```bash
curl -X POST http://127.0.0.1:5000/analyze \
  -F "resume=@data/sample_resume.pdf" \
  -F "job_description=Looking for a Python developer with Flask, NLP and Machine Learning experience."
```

Response:
```json
{
  "skills_found": ["python", "flask", "nlp"],
  "job_skills": ["python", "machine learning", "flask", "nlp"],
  "missing_skills": ["machine learning"],
  "match_score": 15.75
}
```
`GET /health` returns `{"status": "ok"}`.

### Tests
```bash
python -m unittest discover -s tests -v
```

## 🗂️ Project structure
```
├── app.py               # Flask API (/analyze, /health)
├── resume_parser.py     # PDF -> text
├── skill_extractor.py   # keyword skill matching
├── similarity.py        # TF-IDF + cosine similarity
├── tests/test_analyzer.py
├── data/sample_resume.pdf
└── screenshorts/        # demo screenshot (folder name as uploaded)
```

## 📸 Demo
![API Response](screenshorts/postman-response.png.png)

## ⚠️ Honest limitations
- Skill extraction is a curated keyword list, not a trained NER model — skills not on the list are missed.
- TF-IDF measures shared vocabulary, not semantic fit; repeating job keywords inflates the score.
- Scanned/image-only PDFs have no extractable text and need OCR first (the API returns a clear 422 error for those).

## 🔭 Future improvements
- Multi-resume ranking against one job description
- Embedding-based semantic matching to compare against the TF-IDF baseline
- Streamlit frontend + deployment

## 👤 Author
Hari Kiran Mannava
