from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

from app.prompts import RESUME_FEEDBACK_PROMPT


# =========================================================
# OpenAI Client
# =========================================================

client = OpenAI()


# =========================================================
# Generate Resume Feedback
# =========================================================

def generate_resume_feedback(
    resume_text: str,
    job_description: str,
    ats_score: dict,
):
    """
    Generate AI-powered resume feedback
    using LLM analysis.
    """

    # -----------------------------------------------------
    # Build Prompt
    # -----------------------------------------------------

    prompt = RESUME_FEEDBACK_PROMPT.format(
        resume_text=resume_text,
        job_description=job_description,
        ats_score=ats_score,
    )

    # -----------------------------------------------------
    # Generate LLM Response
    # -----------------------------------------------------

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert AI resume reviewer "
                    "and hiring consultant."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.4,
    )

    # -----------------------------------------------------
    # Extract Response
    # -----------------------------------------------------

    feedback = response.choices[0].message.content

    return feedback