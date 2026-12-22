"""Keyword-based skill extraction.

This is deliberately simple and explainable: a curated skill list matched
on word boundaries, so "java" does not match inside "javascript" and
results come back in a stable order. It is not a trained NER model --
see the README limitations section.
"""

import re

SKILLS_LIST = [
    "python",
    "java",
    "c++",
    "machine learning",
    "deep learning",
    "flask",
    "mongodb",
    "sql",
    "react",
    "nlp",
    "computer vision",
    "langchain",
    "openai",
    "yolo",
]


def extract_skills(text):
    """Return the known skills mentioned in *text*, in SKILLS_LIST order."""
    if not text:
        return []
    lowered = text.lower()
    found = []
    for skill in SKILLS_LIST:
        # (?<![a-z0-9]) / (?![a-z0-9]) act as word boundaries that also
        # work for skills ending in symbols, e.g. "c++".
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, lowered):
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
