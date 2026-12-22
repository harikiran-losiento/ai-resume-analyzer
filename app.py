"""Flask API: POST a resume PDF + job description, get skills + match score."""

import os
import tempfile

from flask import Flask, jsonify, request
from werkzeug.utils import secure_filename

from resume_parser import extract_text_from_pdf
from similarity import calculate_similarity
from skill_extractor import compare_skills

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@app.route("/analyze", methods=["POST"])
def analyze_resume():
    pdf = request.files.get("resume")
    job_description = request.form.get("job_description", "").strip()

    if pdf is None or not pdf.filename:
        return jsonify({"error": "Attach a resume PDF as form field 'resume'."}), 400
    if not job_description:
        return jsonify({"error": "Provide 'job_description' as a form field."}), 400
    if not secure_filename(pdf.filename).lower().endswith(".pdf"):
        return jsonify({"error": "Resume must be a .pdf file."}), 400

    # Write to a temp file (not data/) so uploads never overwrite the
    # sample resume or linger on disk after the request.
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            pdf.save(tmp.name)
            tmp_path = tmp.name
        resume_text = extract_text_from_pdf(tmp_path)
    except (FileNotFoundError, RuntimeError) as exc:
        return jsonify({"error": str(exc)}), 422
    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.remove(tmp_path)

    comparison = compare_skills(resume_text, job_description)
    return jsonify(
        {
            **comparison,
            "match_score": calculate_similarity(resume_text, job_description),
        }
    )


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
