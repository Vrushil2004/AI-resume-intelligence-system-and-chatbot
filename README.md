# AI Resume Intelligence System

## Overview

AI Resume Intelligence System is an enterprise-style AI platform that automates:

- Resume Parsing
- Skill Extraction
- Semantic Resume ↔ Job Matching
- ATS-Style Scoring
- AI-Powered Resume Feedback
- Contextual Resume Q&A

The platform uses NLP, embeddings, semantic similarity, and LLM-powered reasoning to help candidates optimize resumes for targeted job roles.

---

# Key Features

- Resume Parsing (PDF & DOCX)
- Skill & Experience Extraction
- Semantic Job Matching
- ATS Score Calculation
- AI-Powered Resume Suggestions
- Contextual Resume Q&A Assistant
- FastAPI Backend
- Streamlit Frontend
- Modular AI Engineering Architecture

---

# System Architecture

```text
Resume Upload
      ↓
Resume Parsing
      ↓
Information Extraction
      ↓
Embedding Generation
      ↓
Semantic Similarity Matching
      ↓
ATS Score Calculation
      ↓
AI Feedback Generation
      ↓
Contextual Resume Q&A
```

---

# Tech Stack

## Programming
- Python

## AI / NLP
- Sentence Transformers
- Semantic Embeddings
- Cosine Similarity
- OpenAI GPT Models

## Backend
- FastAPI

## Frontend
- Streamlit

## Resume Processing
- pdfplumber
- python-docx

## Deployment
- Docker

---

# Project Structure

```text
ai-resume-intelligence/
│
├── app/
│   ├── main.py
│   ├── parser.py
│   ├── extraction.py
│   ├── matching.py
│   ├── scoring.py
│   ├── feedback.py
│   ├── chatbot.py
│   ├── prompts.py
│   ├── memory.py
│   ├── utils.py
│
├── data/
│   ├── resumes/
│   ├── job_descriptions/
│   ├── processed/
│
├── models/
│   ├── embeddings/
│
├── notebooks/
│
├── tests/
│   ├── test_parser.py
│   ├── test_matching.py
│   ├── test_scoring.py
│
├── streamlit_app.py
│
├── requirements.txt
├── Dockerfile
├── README.md
├── .gitignore
├── .env
```

---

# Installation

## Clone Repository

```bash
git clone <your_repository_url>
cd ai-resume-intelligence
```

---

## Create Virtual Environment

```bash
python -m venv myenv
```

---

## Activate Environment

### Windows

```bash
myenv\Scripts\activate
```

### Linux / Mac

```bash
source myenv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
```

---

# Run FastAPI Backend

```bash
uvicorn app.main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

---

# Run Streamlit Frontend

Open second terminal:

```bash
streamlit run streamlit_app.py
```

Frontend runs at:

```text
http://localhost:8501
```

---

# API Endpoints

## Upload Resume

```http
POST /upload-resume
```

---

## Resume ↔ Job Matching

```http
POST /match
```

---

## Resume Q&A Assistant

```http
POST /chat
```

---

# Example Workflow

```text
Upload Resume
      ↓
Extract Skills & Experience
      ↓
Paste Job Description
      ↓
Semantic Matching
      ↓
ATS Score
      ↓
AI Resume Suggestions
      ↓
Contextual Resume Q&A
```

---

# Applications

- AI Recruitment Systems
- ATS Platforms
- Resume Screening Systems
- Hiring Intelligence Platforms
- Talent Analytics
- Candidate Evaluation Systems

---

# Future Improvements

- Multi-Resume Ranking
- Recruiter Dashboard
- Interview Question Generation
- Resume Redesign Suggestions
- Multi-Language Resume Parsing
- Vector Database Integration
- Authentication System
- Cloud Deployment

---

# Author

Vrushil Shah

MSc Data Science | AI/ML Engineer | Applied AI & GenAI Systems