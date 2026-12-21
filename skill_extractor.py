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
