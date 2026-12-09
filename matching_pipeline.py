from resume_processor import process_resume
from keyword_extractor import extract_keywords
from database import get_all_jobs
from job_matcher import rank_jobs

def match_resume_file(file_path):
    """
    Process a resume file and return the top job matches.

    Parameters:
        file_path: Path to the resume file.

    Returns:
        List of ranked job dictionaries.
    """

    # Process resume and extract text
    resume_text = process_resume(file_path)

    # Extract resume keywords
    resume_keywords = extract_keywords(resume_text)

    # Fetch jobs from the database
    jobs = get_all_jobs()

    # Rank jobs and return matches
    matches = rank_jobs(resume_keywords, jobs)
    
    return matches