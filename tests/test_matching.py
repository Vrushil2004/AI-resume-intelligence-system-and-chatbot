from app.matching import (
    generate_embedding,
    match_resume_to_job,
)


# =========================================================
# Test Embedding Generation
# =========================================================

def test_generate_embedding():
    """
    Test embedding generation.
    """

    sample_text = (
        "Python machine learning engineer"
    )

    embedding = generate_embedding(
        sample_text
    )

    # -----------------------------------------------------
    # Validate Embedding
    # -----------------------------------------------------

    assert embedding is not None

    assert len(embedding) > 0

    print(
        "\n Embedding generation test passed"
    )


# =========================================================
# Test Resume Matching
# =========================================================

def test_resume_matching():
    """
    Test semantic similarity matching.
    """

    resume_text = """
    Python developer with machine learning,
    FastAPI, NLP, and Docker experience.
    """

    job_description = """
    Looking for AI Engineer with experience
    in Python, NLP, FastAPI, and deployment.
    """

    similarity_score = match_resume_to_job(
        resume_text,
        job_description,
    )

    # -----------------------------------------------------
    # Validate Similarity Score
    # -----------------------------------------------------

    assert isinstance(
        similarity_score,
        float,
    )

    assert 0 <= similarity_score <= 100

    print(
        "\n Resume matching test passed"
    )


# =========================================================
# Run Tests Directly
# =========================================================

if __name__ == "__main__":

    test_generate_embedding()

    test_resume_matching()