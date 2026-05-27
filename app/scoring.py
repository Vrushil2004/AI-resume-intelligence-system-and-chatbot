# =========================================================
# ATS Score Calculation
# =========================================================

def calculate_match_score(
    similarity_score: float
):
    """
    Calculate ATS-style match score
    based on semantic similarity.
    """

    # -----------------------------------------------------
    # Normalize Score
    # -----------------------------------------------------

    if similarity_score >= 85:

        grade = "Excellent Match"

    elif similarity_score >= 70:

        grade = "Good Match"

    elif similarity_score >= 50:

        grade = "Average Match"

    else:

        grade = "Low Match"

    # -----------------------------------------------------
    # Final ATS Score
    # -----------------------------------------------------

    ats_result = {
        "match_score": round(
            similarity_score,
            2,
        ),
        "grade": grade,
    }

    return ats_result