from pathlib import Path

import pdfplumber
import docx


# =========================================================
# Save Uploaded Resume
# =========================================================

UPLOAD_DIR = "data/resumes"

Path(UPLOAD_DIR).mkdir(
    parents=True,
    exist_ok=True,
)


# =========================================================
# Parse Resume
# =========================================================

async def parse_resume(file):
    """
    Parse uploaded resume file.

    Supported formats:
    - PDF
    - DOCX
    """

    # -----------------------------------------------------
    # Save Uploaded File
    # -----------------------------------------------------

    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as buffer:

        content = await file.read()

        buffer.write(content)

    # -----------------------------------------------------
    # Extract Text Based on File Type
    # -----------------------------------------------------

    if file.filename.endswith(".pdf"):

        extracted_text = extract_pdf_text(
            file_path
        )

    elif file.filename.endswith(".docx"):

        extracted_text = extract_docx_text(
            file_path
        )

    else:

        raise ValueError(
            "Unsupported file format. Upload PDF or DOCX."
        )

    return extracted_text


# =========================================================
# PDF Text Extraction
# =========================================================

def extract_pdf_text(
    file_path: str
):
    """
    Extract text from PDF resume.
    """

    text = ""

    with pdfplumber.open(file_path) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"

    return text


# =========================================================
# DOCX Text Extraction
# =========================================================

def extract_docx_text(
    file_path: str
):
    """
    Extract text from DOCX resume.
    """

    document = docx.Document(file_path)

    text = "\n".join(
        [
            paragraph.text
            for paragraph in document.paragraphs
        ]
    )

    return text