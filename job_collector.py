import requests
from config import ADZUNA_APP_ID, ADZUNA_APP_KEY

# Adzuna US job search endpoint
ADZUNA_URL = "https://api.adzuna.com/v1/api/jobs/us/search/1"

def fetch_jobs(query, results_per_page=20, requester=None):
    """
    Request job postings from Adzuna.

    Parameters:
        query: Keywords used to search for jobs.
        results_per_page: Maximum number of results to retrieve.
        requester: Optional custom request function for testing.

    Returns:
        List of raw job postings from the API.
    """

    # Use requests.get if no requester was provided
    if requester is None:
        requester = requests.get

    # Set up API request parameters
    params = {
        "app_id": ADZUNA_APP_ID,
        "app_key": ADZUNA_APP_KEY,
        "results_per_page": results_per_page,
        "what": query,
        "full_time": 1,
        "content-type": "application/json"
    }

    # Send the API request
    response = requester(ADZUNA_URL, params=params, timeout=15)

    # Check response status
    response.raise_for_status()

    # Convert response to JSON
    data = response.json()

    # Return the job results
    return data.get("results", [])

def extract_job_information(job):
    """Extract job fields from a raw Adzuna posting."""

    employer = job.get("company") or {}
    location = job.get("location") or {}

    return {
        "title": job.get("title"),
        "link": job.get("redirect_url"),
        "salary_min": job.get("salary_min"),
        "salary_max": job.get("salary_max"),
        "source_id": job.get("id"),
        "employer": employer.get("display_name"),
        "description": job.get("description"),
        "location": location.get("display_name"),
        "posted_date": job.get("created")
    }

def normalize_job(job):
    """
    Convert an Adzuna job posting into our standard format.

    Parameters:
        job: A single raw job posting from Adzuna.

    Returns:
        Dictionary containing standardized job information,
        or None if the posting is invalid.
    """

    # Extract fields from the API response
    job_information = extract_job_information(job)

    # Validate required information
    if not all(job_information[key] for key in ("title", "link", "source_id")):
        return None

    # Clean up text fields
    job_information["title"] = job_information["title"].strip()
    job_information["link"] = job_information["link"].strip()

    # Convert salary values
    salary_min = float(job_information["salary_min"]) if job_information["salary_min"] is not None else None
    salary_max = float(job_information["salary_max"]) if job_information["salary_max"] is not None else None

    # Store salary as a tuple
    salary = (salary_min, salary_max)

    # Return standardized job dictionary
    return {
        "title": job_information["title"],
        "link": job_information["link"],
        "salary": salary,
        "source_id": job_information["source_id"],
        "employer": job_information["employer"],
        "description": job_information["description"],
        "location": job_information["location"],
        "posted_date": job_information["posted_date"]
    }

def collect_jobs(query, results_per_page=20):
    """
    Collect and normalize job postings.

    Returns:
        List of standardized job dictionaries.
    """

    # Retrieve raw jobs using fetch_jobs()
    raw_jobs = fetch_jobs(query, results_per_page)
    # Normalize each job
    standardized_jobs = [normalize_job(job) for job in raw_jobs]

    # Skip invalid postings
    standardized_jobs = [job for job in standardized_jobs if job is not None]

    # Return the cleaned list
    return standardized_jobs