
from keyword_extractor import extract_keywords
from database import get_all_jobs

def extract_job_keywords(description):
    """
    Extract keywords and their frequencies from a job description.

    Parameters:
        description: Job description text.

    Returns:
        Dictionary of keywords and their frequencies.
    """

    # Extract keywords from the job description
    job_keywords = extract_keywords(description)

    return job_keywords


def calculate_match_score(resume_keywords, job_keywords):
    """
    Calculate how closely a job matches the resume.

    Parameters:
        resume_keywords: Resume keyword-frequency dictionary.
        job_keywords: Job keyword-frequency dictionary.

    Returns:
        Numerical match score.
    """

    # Initialize score
    score = 0

    # Compare resume keywords against job keywords
    for keyword, freq in resume_keywords.items():
        if keyword in job_keywords:
            # Increase score based on frequency
            score += freq

    # Calculate weighted match score
    total_resume_freq = sum(resume_keywords.values())
    if total_resume_freq > 0:
        score /= total_resume_freq

    # Return score
    return score


def find_matched_keywords(resume_keywords, job_keywords):
    """
    Find keywords shared between the resume and a job.

    Parameters:
        resume_keywords: Resume keyword-frequency dictionary.
        job_keywords: Job keyword-frequency dictionary.

    Returns:
        List of matching keywords.
    """

    # Find keywords present in both dictionaries
    matched_keywords = [keyword for keyword in resume_keywords if keyword in job_keywords]

    return matched_keywords


def rank_jobs(resume_keywords, jobs, top_n=5):
    """
    Rank jobs based on their match scores.

    Parameters:
        resume_keywords: Resume keyword-frequency dictionary.
        jobs: List of jobs retrieved from the database.
        top_n: Number of highest-ranking jobs to return.

    Returns:
        List of jobs sorted by match score.
    """

    # Initialize a list for ranked jobs
    job_rankings = []

    # Loop through each job
    for job in jobs:
        description = job["description"] or ""
        title = job["title"] or ""

        # Extract keywords from the description and title
        job_keywords = extract_job_keywords(description)
        title_keywords = extract_job_keywords(title)

        # Calculate separate scores
        description_score = calculate_match_score(
            resume_keywords, job_keywords
        )

        title_score = calculate_match_score(
            resume_keywords, title_keywords
        )

        # Give the description 80% weight and title 20%
        match_score = (description_score * 0.80) + (title_score * 0.20)

        # Include matches from both the title and description
        matched_keywords = list(set(
            find_matched_keywords(resume_keywords, job_keywords)
            + find_matched_keywords(resume_keywords, title_keywords)
        ))

        job["match_score"] = match_score
        job["matched_keywords"] = sorted(matched_keywords)

        job_rankings.append(job)

    job_rankings.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    return job_rankings[:top_n]


def get_top_matches(resume_keywords, top_n=5):
    """
    Retrieve jobs from the database and return the highest matches.

    Parameters:
        resume_keywords: Resume keyword-frequency dictionary.
        top_n: Number of jobs to return.

    Returns:
        List of top matching jobs.
    """

    # Retrieve all jobs from the database
    jobs = get_all_jobs()

    # Rank the jobs
    ranked_jobs = rank_jobs(resume_keywords, jobs, top_n)

    # Return the results
    return ranked_jobs
