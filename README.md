# AI Resume Analyzer

An NLP-powered AI application that analyzes resumes, extracts technical skills, and compares resumes against job descriptions using TF-IDF vectorization and cosine similarity.

---

## Features

- Resume PDF text extraction
- NLP-based skill extraction
- TF-IDF vectorization
- Cosine similarity scoring
- REST API backend using Flask
- JSON response generation
- Resume-job matching system

---

## Tech Stack

### Backend
- Python
- Flask

### AI / ML
- spaCy
- Scikit-learn
- TF-IDF
- Cosine Similarity

### Tools
- Postman
- VS Code

---

## Project Structure

```bash
AI-RESUME-ANALYZER/
│
├── data/
│   └── sample_resume.pdf
│
├── screenshots/
│
├── app.py
├── resume_parser.py
├── skill_extractor.py
├── similarity.py
├── test.py
├── requirements.txt
└── README.md

```

---

## API Endpoint

### POST `/analyze`

#### Input
- Resume PDF
- Job Description

#### Output

```json
{
  "skills_found": [
    "python",
    "flask",
    "nlp"
  ],
  "match_score": 15.75
}
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python app.py
```

Server runs on:

```bash
http://127.0.0.1:5000
```

---

## Project Demo

### API Response

![API Response](screenshots/postman-response.png)

---

## Future Improvements

- Streamlit frontend UI
- Resume ranking system
- Missing skill recommendations
- OpenAI-powered resume feedback
- Multi-resume comparison
- Deployment on Render/Heroku

---

## Author

Hari Kiran Mannava