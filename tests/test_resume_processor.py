import pytest
from pathlib import Path
from resume_processor import (
    extract_pdf_text,
    extract_docx_text,
    validate_resume_file,
    process_resume
)


# Test that a valid PDF file passes validation
def test_validate_resume_file_pdf():
    file_path = Path("tests/resumes/sample.pdf")
    assert validate_resume_file(file_path) is True


# Test that a valid DOCX file passes validation
def test_validate_resume_file_docx():
    file_path = Path("tests/resumes/sample.docx")
    assert validate_resume_file(file_path) is True


# Test that an unsupported file extension fails validation
def test_validate_resume_file_unsupported():
    file_path = Path("tests/resumes/sample.txt")
    assert validate_resume_file(file_path) == False


# Test that a nonexistent file raises FileNotFoundError
def test_validate_resume_file_missing():
    file_path = Path("tests/resumes/nonexistent.pdf")
    with pytest.raises(FileNotFoundError):
        validate_resume_file(file_path)


# Test that PDF text extraction returns text
def test_extract_pdf_text():
    file_path = Path("tests/resumes/sample.pdf")
    text = extract_pdf_text(file_path)
    assert isinstance(text, str)
    assert len(text) > 0


# Test that DOCX text extraction returns text
def test_extract_docx_text():
    file_path = Path("tests/resumes/sample.docx")
    text = extract_docx_text(file_path)
    assert isinstance(text, str)
    assert len(text) > 0


# Test that process_resume correctly processes a PDF
def test_process_resume_pdf():
    file_path = Path("tests/resumes/sample.pdf")
    result = process_resume(file_path)
    assert isinstance(result, str)
    assert len(result) > 0


# Test that process_resume correctly processes a DOCX
def test_process_resume_docx():
    file_path = "tests/resumes/sample.docx"
    result = process_resume(file_path)
    assert isinstance(result, str)
    assert len(result) > 0


# Test that process_resume rejects unsupported formats
def test_process_resume_unsupported_format():
    file_path = Path("tests/resumes/sample.txt")
    with pytest.raises(ValueError):
        process_resume(file_path)


# Test that process_resume rejects resumes with no readable text
def test_process_resume_empty_text():
    file_path = Path("tests/resumes/empty.pdf")
    with pytest.raises(ValueError):
        process_resume(file_path)