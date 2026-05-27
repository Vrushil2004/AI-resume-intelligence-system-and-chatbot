import requests
import streamlit as st


# =========================================================
# Streamlit Configuration
# =========================================================

st.set_page_config(
    page_title="AI Resume Intelligence System",
    page_icon="📄",
    layout="wide",
)

st.title("AI Resume Intelligence System")

st.markdown(
    """
AI-powered platform for:
- Resume Parsing
- Semantic Job Matching
- ATS Scoring
- Resume Feedback
- Contextual Resume Q&A
"""
)

BASE_URL = "http://127.0.0.1:8000"


# =========================================================
# Sidebar
# =========================================================

st.sidebar.header("Resume Intelligence Workflow")


# =========================================================
# Resume Upload Section
# =========================================================

st.subheader("Upload Resume")

uploaded_resume = st.file_uploader(
    "Upload Resume (PDF or DOCX)",
    type=["pdf", "docx"],
)

resume_context = ""


if uploaded_resume is not None:

    files = {
        "file": (
            uploaded_resume.name,
            uploaded_resume,
            uploaded_resume.type,
        )
    }

    if st.button("Parse Resume"):

        response = requests.post(
            f"{BASE_URL}/upload-resume",
            files=files,
        )

        if response.status_code == 200:

            result = response.json()

            resume_context = result[
                "parsed_text"
            ]

            st.success(
                "Resume parsed successfully"
            )

            # -------------------------------------------------
            # Extracted Information
            # -------------------------------------------------

            st.subheader(
                "Extracted Information"
            )

            st.json(
                result[
                    "extracted_information"
                ]
            )

            # -------------------------------------------------
            # Resume Preview
            # -------------------------------------------------

            st.subheader(
                "Resume Preview"
            )

            st.text_area(
                "Parsed Resume Text",
                value=resume_context,
                height=300,
            )

        else:

            st.error(
                "Resume parsing failed"
            )


# =========================================================
# Job Description Matching
# =========================================================

st.subheader("Resume ↔ Job Matching")

job_description = st.text_area(
    "Paste Job Description",
    height=250,
)

resume_text_input = st.text_area(
    "Paste Resume Text",
    height=250,
)

if st.button("Analyze Resume Match"):

    payload = {
        "resume_text": resume_text_input,
        "job_description": job_description,
    }

    response = requests.post(
        f"{BASE_URL}/match",
        json=payload,
    )

    if response.status_code == 200:

        result = response.json()

        st.success(
            "Resume analysis completed"
        )

        # -------------------------------------------------
        # Similarity Score
        # -------------------------------------------------

        st.subheader(
            "Similarity Score"
        )

        st.metric(
            label="Semantic Match %",
            value=f"{result['similarity_score']}%",
        )

        # -------------------------------------------------
        # ATS Score
        # -------------------------------------------------

        st.subheader(
            "ATS Score"
        )

        st.json(
            result["ats_score"]
        )

        # -------------------------------------------------
        # AI Feedback
        # -------------------------------------------------

        st.subheader(
            "AI Resume Feedback"
        )

        st.write(
            result["feedback"]
        )

    else:

        st.error(
            "Resume analysis failed"
        )


# =========================================================
# Resume Chatbot
# =========================================================

st.subheader("Resume Q&A Assistant")

chat_question = st.text_input(
    "Ask question about resume",
    placeholder=(
        "How can I improve my resume for AI Engineer roles?"
    ),
)

chat_context = st.text_area(
    "Paste Resume Context",
    height=200,
)

if st.button("Ask AI Assistant"):

    payload = {
        "question": chat_question,
        "context": chat_context,
    }

    response = requests.post(
        f"{BASE_URL}/chat",
        json=payload,
    )

    if response.status_code == 200:

        result = response.json()

        st.success(
            "AI response generated"
        )

        st.subheader(
            " AI Assistant Response"
        )

        st.write(
            result["response"]
        )

    else:

        st.error(
            "Chatbot request failed"
        )