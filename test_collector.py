from job_collector import normalize_job

# Sample Adzuna job posting
sample_job = {
    "id": "12345",
    "title": "Junior Software Developer",
    "redirect_url": "https://example.com/job/12345",
    "salary_min": 60000,
    "salary_max": 80000,
    "company": {
        "display_name": "Example Company"
    },
    "description": "Develop and maintain software applications.",
    "location": {
        "display_name": "St. Louis, MO"
    },
    "created": "2026-11-12T10:00:00Z"
}

# Normalize the sample job
result = normalize_job(sample_job)

# Display the result
print(result)

from database import init_db, upsert_jobs, get_all_jobs

# Initialize the database
init_db()

# Insert the normalized job
count = upsert_jobs([result])
print("Jobs processed:", count)

# Retrieve stored jobs
jobs = get_all_jobs()
print("Stored jobs:", jobs)

# Change the existing job's title
result["title"] = "Updated Software Developer"

# Insert it again
upsert_jobs([result])

# Retrieve jobs again
jobs = get_all_jobs()
print("After update:", jobs)