from app.scoring import calculate_match_score


# =========================================================
# Test ATS Score Calculation
# =========================================================

def test_scoring_system():
    """
    Test ATS scoring pipeline.
    """

    sample_similarity_score = 82.5

    result = calculate_match_score(
        sample_similarity_score
    )

    # -----------------------------------------------------
    # Validate Output Structure
    # -----------------------------------------------------

    assert "match_score" in result

    assert "grade" in result

    # -----------------------------------------------------
    # Validate Match Score
    # -----------------------------------------------------

    assert (
        result["match_score"]
        == sample_similarity_score
    )

    # -----------------------------------------------------
    # Validate Grade
    # -----------------------------------------------------

    valid_grades = [
        "Excellent Match",
        "Good Match",
        "Average Match",
        "Low Match",
    ]

    assert result["grade"] in valid_grades

    print(
        "\n ATS scoring test passed"
    )


# =========================================================
# Run Test Directly
# =========================================================

if __name__ == "__main__":

    test_scoring_system()