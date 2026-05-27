from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

import numpy as np


# =========================================================
# Load Embedding Model
# =========================================================

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# =========================================================
# Generate Embeddings
# =========================================================

def generate_embedding(
    text: str
):
    """
    Generate sentence embedding
    for input text.
    """

    embedding = embedding_model.encode(
        text,
        convert_to_numpy=True,
    )

    return embedding


# =========================================================
# Resume ↔ Job Matching
# =========================================================

def match_resume_to_job(
    resume_text: str,
    job_description: str,
):
    """
    Calculate semantic similarity
    between resume and job description.
    """

    # -----------------------------------------------------
    # Generate Embeddings
    # -----------------------------------------------------

    resume_embedding = generate_embedding(
        resume_text
    )

    jd_embedding = generate_embedding(
        job_description
    )

    # -----------------------------------------------------
    # Reshape Embeddings
    # -----------------------------------------------------

    resume_embedding = np.array(
        resume_embedding
    ).reshape(1, -1)

    jd_embedding = np.array(
        jd_embedding
    ).reshape(1, -1)

    # -----------------------------------------------------
    # Cosine Similarity
    # -----------------------------------------------------

    similarity_score = cosine_similarity(
        resume_embedding,
        jd_embedding,
    )[0][0]

    # -----------------------------------------------------
    # Convert to Percentage
    # -----------------------------------------------------

    similarity_percentage = round(
        float(similarity_score * 100),
        2,
    )

    return similarity_percentage