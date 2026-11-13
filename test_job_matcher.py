from job_matcher import (
    calculate_match_score,
    extract_job_keywords,
    find_matched_keywords,
    rank_jobs
)

resume_keywords = {
    "python": 5,
    "sql": 3,
    "docker": 2
}

jobs = [
    {
        "title": "Python Developer",
        "description": "Python Python SQL SQL Docker"
    },
    {
        "title": "SQL Developer",
        "description": "SQL SQL SQL Java"
    },
    {
        "title": "Java Developer",
        "description": "Java Java Java"
    },
    {
        "title": "Full Stack Developer",
        "description": "Python SQL JavaScript Docker"
    },
    {
        "title": "Unknown Developer",
        "description": None
    }
]

from database import init_db, get_all_jobs
from job_matcher import get_top_matches

# Make sure the database exists
init_db()

# Check the database contents
jobs = get_all_jobs()
print(f"Number of jobs in database: {len(jobs)}")

# Test matching against database jobs
resume_keywords = {
    "python": 5,
    "sql": 3,
    "docker": 2,
    "javascript": 2
}

print("\nTesting get_top_matches...")
matches = get_top_matches(resume_keywords)

for job in matches:
    print(f"\nTitle: {job['title']}")
    print(f"Employer: {job['employer']}")
    print(f"Match Score: {job['match_score'] * 100:.1f}%")
    print(f"Matched Keywords: {job['matched_keywords']}")
    print(f"Link: {job['link']}")