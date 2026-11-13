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

def process_resume(file_path):
    """
    Process a resume file and extract its text.

    Parameters:
        file_path: Path to the resume file.

    Returns:
        Extracted resume text as a string.
    """

    # Convert file_path into a Path object
    file_path = Path(file_path)

    # Check whether the file exists
    if not file_path.exists() or not file_path.is_file():
        raise FileNotFoundError("File not found")

    # Identify the file extension
    file_extension = file_path.suffix.lower()

    # If PDF, call extract_pdf_text()
    if file_extension == ".pdf":
        extracted_text = extract_pdf_text(file_path)
    # If DOCX, call extract_docx_text()
    elif file_extension == ".docx":
        extracted_text = extract_docx_text(file_path)
    # Otherwise, raise an error for unsupported formats
    else:
        raise ValueError("Unsupported file format. Please provide a PDF or DOCX file.")

    # Check whether any readable text was extracted
    if not extracted_text:
        raise ValueError("No readable text found in the resume.")

    # Return the extracted text
    return extracted_text