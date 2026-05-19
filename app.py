from flask import Flask, request, jsonify

from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from similarity import calculate_similarity

app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze_resume():

    pdf = request.files["resume"]

    job_description = request.form["job_description"]

    pdf_path = "data/" + pdf.filename

    pdf.save(pdf_path)

    resume_text = extract_text_from_pdf(pdf_path)

    skills = extract_skills(resume_text)

    score = calculate_similarity(
        resume_text,
        job_description
    )

    return jsonify({
        "skills_found": skills,
        "match_score": score
    })

if __name__ == "__main__":
    app.run(debug=True)