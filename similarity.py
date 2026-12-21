"""TF-IDF + cosine-similarity match score between resume and job text."""


def calculate_similarity(resume_text, job_description):
    """Return a 0-100 lexical match score, rounded to 2 decimals.

    Empty input scores 0.0 instead of crashing scikit-learn with an
    empty-vocabulary error. Note this measures shared vocabulary, not
    semantic fit -- a resume can score well by repeating job keywords.
    """
    if not (resume_text or "").strip() or not (job_description or "").strip():
        return 0.0

    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    vectorizer = TfidfVectorizer(stop_words="english")
    try:
        tfidf_matrix = vectorizer.fit_transform([resume_text, job_description])
    except ValueError:
        # Both texts were only stop words / single characters.
        return 0.0

    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(float(score) * 100, 2)
