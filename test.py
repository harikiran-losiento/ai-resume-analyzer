from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from similarity import calculate_similarity

resume_text = extract_text_from_pdf("data/sample_resume.pdf")

skills = extract_skills(resume_text)

job_description = """
Looking for a Python developer with Machine Learning,
Flask, NLP, MongoDB, and Computer Vision experience.
"""

score = calculate_similarity(
    resume_text,
    job_description
)

print("Skills Found:")
print(skills)

print("\nMatch Score:")
print(str(score) + "%")