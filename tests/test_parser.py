from pathlib import Path

from app.parser import (
    extract_pdf_text,
    extract_docx_text,
)


# =========================================================
# Test PDF Parsing
# =========================================================

def test_pdf_parser():
    """
    Test PDF resume parsing.
    """

    sample_pdf = (
        "data/resumes/sample_resume.pdf"
    )

    # -----------------------------------------------------
    # Validate File Exists
    # -----------------------------------------------------

    assert Path(sample_pdf).exists()

    # -----------------------------------------------------
    # Extract Text
    # -----------------------------------------------------

    extracted_text = extract_pdf_text(
        sample_pdf
    )

    # -----------------------------------------------------
    # Validate Output
    # -----------------------------------------------------

    assert isinstance(
        extracted_text,
        str,
    )

    assert len(extracted_text) > 0

    print(
        "\n PDF parsing test passed"
    )


# =========================================================
# Test DOCX Parsing
# =========================================================

def test_docx_parser():
    """
    Test DOCX resume parsing.
    """

    sample_docx = (
        "data/resumes/sample_resume.docx"
    )

    # -----------------------------------------------------
    # Validate File Exists
    # -----------------------------------------------------

    assert Path(sample_docx).exists()

    # -----------------------------------------------------
    # Extract Text
    # -----------------------------------------------------

    extracted_text = extract_docx_text(
        sample_docx
    )

    # -----------------------------------------------------
    # Validate Output
    # -----------------------------------------------------

    assert isinstance(
        extracted_text,
        str,
    )

    assert len(extracted_text) > 0

    print(
        "\n DOCX parsing test passed"
    )


# =========================================================
# Run Tests Directly
# =========================================================

if __name__ == "__main__":

    test_pdf_parser()

    test_docx_parser()