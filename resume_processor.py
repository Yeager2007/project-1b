from pathlib import Path
from pypdf import PdfReader
from docx import Document

def extract_pdf_text(file_path):
    """
    Extract text from a PDF resume.

    Parameters:
        file_path: Path to the PDF file.

    Returns:
        Extracted text as a string.
    """

    # Open the PDF using PdfReader
    pdf_reader = PdfReader(file_path)

    # Create a list to hold extracted text
    text_list = []

    # Loop through every page
    for page in pdf_reader.pages:
        # Extract text from the current page
        page_text = page.extract_text()
        # Add it to the list if text was found
        if page_text:
            text_list.append(page_text)

    # Combine the extracted text and return it
    return "\n".join(text_list)

def extract_docx_text(file_path):
    """
    Extract text from a DOCX resume.

    Parameters:
        file_path: Path to the DOCX file.

    Returns:
        Extracted text as a string.
    """

    # Open the document using Document()
    doc = Document(file_path)

    # Create a list to hold extracted text
    text_list = []

    # Loop through the document paragraphs
    for paragraph in doc.paragraphs:
        # Add each paragraph's text to the list
        text_list.append(paragraph.text)

    # Loop through the document's tables
    for table in doc.tables:
        # Loop through each row
        for row in table.rows:
            # Loop through each cell
            for cell in row.cells:
                # Add the cell's text to the list
                text_list.append(cell.text)

    # Combine and return the extracted text
    return "\n".join(text_list)

def validate_resume_file(file_path):
    """
    Validate that the resume exists and uses a supported format.

    Returns:
        True if the file format is valid, False otherwise.
    """
    if not file_path.exists() or not file_path.is_file():
        raise FileNotFoundError("File not found")

    return file_path.suffix.lower() in [".pdf", ".docx"]


def process_resume(file_path):
    file_path = Path(file_path)

    if not validate_resume_file(file_path):
        raise ValueError(
            "Unsupported file format. Please provide a PDF or DOCX file."
        )

    file_extension = file_path.suffix.lower()

    if file_extension == ".pdf":
        extracted_text = extract_pdf_text(file_path)
    elif file_extension == ".docx":
        extracted_text = extract_docx_text(file_path)

    if not extracted_text.strip():
        raise ValueError("No readable text found in the resume.")

    return extracted_text