import re


# =========================================================
# Skill Keywords
# =========================================================

SKILL_KEYWORDS = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "fastapi",
    "streamlit",
    "docker",
    "aws",
    "azure",
    "nlp",
    "rag",
    "genai",
    "llm",
    "data science",
    "pandas",
    "numpy",
    "scikit-learn",
]


# =========================================================
# Extract Resume Information
# =========================================================

def extract_resume_information(
    text: str
):
    """
    Extract structured information
    from resume text.
    """

    extracted_skills = extract_skills(
        text
    )

    extracted_email = extract_email(
        text
    )

    extracted_phone = extract_phone(
        text
    )

    experience_years = extract_experience(
        text
    )

    return {
        "skills": extracted_skills,
        "email": extracted_email,
        "phone": extracted_phone,
        "experience_years": experience_years,
    }


# =========================================================
# Skill Extraction
# =========================================================

def extract_skills(
    text: str
):
    """
    Extract technical skills
    from resume text.
    """

    text_lower = text.lower()

    detected_skills = []

    for skill in SKILL_KEYWORDS:

        if skill.lower() in text_lower:
            detected_skills.append(skill)

    return list(set(detected_skills))


# =========================================================
# Email Extraction
# =========================================================

def extract_email(
    text: str
):
    """
    Extract email from resume.
    """

    email_pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

    matches = re.findall(
        email_pattern,
        text,
    )

    return matches[0] if matches else None


# =========================================================
# Phone Extraction
# =========================================================

def extract_phone(
    text: str
):
    """
    Extract phone number from resume.
    """

    phone_pattern = r"\+?\d[\d\s\-]{8,15}"

    matches = re.findall(
        phone_pattern,
        text,
    )

    return matches[0] if matches else None


# =========================================================
# Experience Extraction
# =========================================================

def extract_experience(
    text: str
):
    """
    Extract years of experience.
    """

    experience_pattern = r"(\d+)\+?\s+years"

    matches = re.findall(
        experience_pattern,
        text.lower(),
    )

    if matches:
        return max(
            [
                int(year)
                for year in matches
            ]
        )

    return 0