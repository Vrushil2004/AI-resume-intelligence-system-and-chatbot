from fastapi import FastAPI, File, UploadFile
from pydantic import BaseModel

from app.parser import parse_resume
from app.extraction import extract_resume_information
from app.matching import match_resume_to_job
from app.scoring import calculate_match_score
from app.feedback import generate_resume_feedback
from app.chatbot import resume_chatbot_response


# =========================================================
# FastAPI Initialization
# =========================================================

app = FastAPI(
    title="AI Resume Intelligence System",
    description="AI-powered resume intelligence platform with semantic matching, ATS scoring, and contextual resume Q&A",
    version="1.0.0",
)


# =========================================================
# Request Schemas
# =========================================================

class MatchRequest(BaseModel):
    resume_text: str
    job_description: str


class ChatRequest(BaseModel):
    question: str
    context: str


# =========================================================
# Root Endpoint
# =========================================================

@app.get("/")
def root():

    return {
        "message": "AI Resume Intelligence System Running"
    }


# =========================================================
# Resume Upload & Parsing
# =========================================================

@app.post("/upload-resume")
async def upload_resume(
    file: UploadFile = File(...)
):

    parsed_text = await parse_resume(file)

    extracted_information = extract_resume_information(
        parsed_text
    )

    return {
        "parsed_text": parsed_text,
        "extracted_information": extracted_information,
    }


# =========================================================
# Resume ↔ Job Matching
# =========================================================

@app.post("/match")
def match_resume(
    request: MatchRequest
):

    similarity_score = match_resume_to_job(
        request.resume_text,
        request.job_description,
    )

    ats_score = calculate_match_score(
        similarity_score
    )

    feedback = generate_resume_feedback(
        request.resume_text,
        request.job_description,
        ats_score,
    )

    return {
        "similarity_score": similarity_score,
        "ats_score": ats_score,
        "feedback": feedback,
    }


# =========================================================
# Resume Chatbot
# =========================================================

@app.post("/chat")
def resume_chatbot(
    request: ChatRequest
):

    response = resume_chatbot_response(
        question=request.question,
        context=request.context,
    )

    return {
        "response": response
    }