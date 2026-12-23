"""Keyword-based skill extraction.

This is deliberately simple and explainable: a curated skill list matched
on word boundaries, so "java" does not match inside "javascript" and
results come back in a stable order. It is not a trained NER model --
see the README limitations section.

A few skills also match a common alias (e.g. "sklearn" counts as
"scikit-learn", "postgres" as "postgresql") and are always reported
under the canonical name, so a resume and a job description that use
different spellings still compare correctly. Ambiguous abbreviations
("ml", "cv", "tf", "js") are intentionally not aliases: they mean
different things in different resumes, and a false "skill found" is
worse than a missed one.
"""

import re

# Canonical skill -> aliases that should also count as that skill.
# Order matters: extract_skills() returns skills in this order, so the
# API response is stable. The original skills keep their positions;
# newer coverage is appended by category below them.
SKILL_ALIASES = {
    # Core languages / AIML (original list)
    "python": [],
    "java": [],
    "c++": [],
    "machine learning": [],
    "deep learning": [],
    "flask": [],
    "mongodb": ["mongo db"],
    "sql": [],
    "react": [],
    "nlp": ["natural language processing"],
    "computer vision": [],
    "langchain": [],
    "openai": [],
    "yolo": [],
    # ML / data libraries
    "tensorflow": [],
    "keras": [],
    "pytorch": [],
    "scikit-learn": ["sklearn", "scikit learn"],
    "pandas": [],
    "numpy": [],
    "opencv": ["open cv"],
    "streamlit": [],
    # Web / backend
    "javascript": [],
    "typescript": [],
    "node.js": ["nodejs", "node js"],
    "rest api": ["restful api", "rest apis"],
    "html": [],
    "css": [],
    # Databases
    "postgresql": ["postgres"],
    "mysql": [],
    # Tools / cloud
    "docker": [],
    "git": [],
    "aws": ["amazon web services"],
    "azure": [],
    "gcp": ["google cloud platform"],
}

SKILLS_LIST = list(SKILL_ALIASES)


def _mentions(lowered_text, phrase):
    # (?<![a-z0-9]) / (?![a-z0-9]) act as word boundaries that also
    # work for skills ending in symbols, e.g. "c++" and "node.js".
    pattern = r"(?<![a-z0-9])" + re.escape(phrase) + r"(?![a-z0-9])"
    return re.search(pattern, lowered_text) is not None


def extract_skills(text):
    """Return the known skills mentioned in *text*, in SKILLS_LIST order.

    Aliases are reported under their canonical skill name, once.
    """
    if not text:
        return []
    lowered = text.lower()
    found = []
    for skill, aliases in SKILL_ALIASES.items():
        if _mentions(lowered, skill) or any(
            _mentions(lowered, alias) for alias in aliases
        ):
            found.append(skill)
    return found


def compare_skills(resume_text, job_description):
    """Compare known skills in a resume against a job description.

    Returns a dict with ``skills_found`` (in the resume), ``job_skills``
    (asked for in the job description) and ``missing_skills`` (asked for
    but not found in the resume). All lists keep SKILLS_LIST order, so
    the API response is stable and easy to explain. This only covers
    skills on the curated list -- a missing skill may simply be phrased
    differently in the resume.
    """
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)
    missing = [skill for skill in job_skills if skill not in resume_skills]
    return {
        "skills_found": resume_skills,
        "job_skills": job_skills,
        "missing_skills": missing,
    }
