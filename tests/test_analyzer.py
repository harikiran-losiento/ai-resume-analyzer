"""Unit tests for the core logic (no PDF or server needed).

Run:  python -m unittest discover -s tests -v
"""

import importlib.util
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resume_parser import extract_text_from_pdf
from similarity import calculate_similarity
from skill_extractor import compare_skills, extract_skills

HAS_SKLEARN = importlib.util.find_spec("sklearn") is not None


class TestExtractSkills(unittest.TestCase):
    def test_finds_known_skills_in_list_order(self):
        text = "Built Flask APIs in Python; some NLP and computer vision work."
        self.assertEqual(
            extract_skills(text), ["python", "flask", "nlp", "computer vision"]
        )

    def test_word_boundaries_avoid_false_positives(self):
        # "javascript" must not also count as "java", and "mysql" must
        # not also count as "sql"; "git" inside "github" must not match.
        self.assertEqual(
            extract_skills("JavaScript and MySQL only"),
            ["javascript", "mysql"],
        )
        self.assertEqual(extract_skills("See my GitHub profile"), [])

    def test_ml_and_web_stack_coverage(self):
        text = (
            "TensorFlow, PyTorch, Docker, Git, pandas, NumPy, "
            "scikit-learn, TypeScript, Node.js, PostgreSQL, AWS, "
            "Streamlit, OpenCV, Keras and REST API experience."
        )
        self.assertEqual(
            extract_skills(text),
            [
                "tensorflow",
                "keras",
                "pytorch",
                "scikit-learn",
                "pandas",
                "numpy",
                "opencv",
                "streamlit",
                "typescript",
                "node.js",
                "rest api",
                "postgresql",
                "docker",
                "git",
                "aws",
            ],
        )

    def test_aliases_report_canonical_name_once(self):
        # A resume saying "sklearn / postgres / NodeJS" must match a job
        # asking for "scikit-learn / PostgreSQL / Node.js".
        self.assertEqual(
            extract_skills("sklearn, postgres, NodeJS, natural language processing"),
            ["nlp", "scikit-learn", "node.js", "postgresql"],
        )
        result = compare_skills(
            "Built models with sklearn and postgres.",
            "Needs scikit-learn, PostgreSQL and Docker.",
        )
        self.assertEqual(result["missing_skills"], ["docker"])

    def test_cpp_and_empty_input(self):
        self.assertEqual(extract_skills("C++ developer"), ["c++"])
        self.assertEqual(extract_skills(""), [])
        self.assertEqual(extract_skills(None), [])


class TestCompareSkills(unittest.TestCase):
    def test_reports_missing_job_skills(self):
        result = compare_skills(
            "Python and Flask developer with NLP projects.",
            "Looking for a Python developer with Flask, NLP and "
            "Machine Learning experience.",
        )
        self.assertEqual(result["skills_found"], ["python", "flask", "nlp"])
        self.assertEqual(
            result["job_skills"],
            ["python", "machine learning", "flask", "nlp"],
        )
        self.assertEqual(result["missing_skills"], ["machine learning"])

    def test_nothing_missing_when_resume_covers_job(self):
        result = compare_skills(
            "Python, SQL and React.", "Python developer who knows SQL."
        )
        self.assertEqual(result["missing_skills"], [])

    def test_empty_inputs(self):
        self.assertEqual(
            compare_skills("", ""),
            {"skills_found": [], "job_skills": [], "missing_skills": []},
        )


class TestSimilarity(unittest.TestCase):
    def test_empty_input_scores_zero(self):
        self.assertEqual(calculate_similarity("", "python flask"), 0.0)
        self.assertEqual(calculate_similarity("python flask", "  "), 0.0)

    @unittest.skipUnless(HAS_SKLEARN, "scikit-learn not installed")
    def test_identical_text_scores_100(self):
        text = "python flask machine learning nlp"
        self.assertEqual(calculate_similarity(text, text), 100.0)

    @unittest.skipUnless(HAS_SKLEARN, "scikit-learn not installed")
    def test_related_scores_higher_than_unrelated(self):
        resume = "python flask rest api machine learning"
        related = calculate_similarity(resume, "python flask developer")
        unrelated = calculate_similarity(resume, "cooking gardening painting")
        self.assertGreater(related, unrelated)


class TestResumeParser(unittest.TestCase):
    def test_missing_file_raises_clear_error(self):
        with self.assertRaises(FileNotFoundError):
            extract_text_from_pdf("data/does-not-exist.pdf")


if __name__ == "__main__":
    unittest.main()
