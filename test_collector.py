from job_collector import fetch_jobs, normalize_job, collect_jobs
from database import init_db, upsert_jobs, get_all_jobs

# Search Adzuna for software developer jobs
query = "software developer"

# Initialize the database
init_db()

# Test fetching raw jobs
raw_jobs = fetch_jobs(query, results_per_page=5)
print("Raw jobs retrieved:", len(raw_jobs))

# Test normalizing one job
if raw_jobs:
    result = normalize_job(raw_jobs[0])
    print("\nNormalized job:")
    print(result)

# Collect and normalize all jobs
jobs = collect_jobs(query, results_per_page=5)
print("\nValid jobs collected:", len(jobs))

# Insert collected jobs into the database
count = upsert_jobs(jobs)
print("Jobs processed:", count)

# Retrieve stored jobs
stored_jobs = get_all_jobs()
print("\nTotal jobs in database:", len(stored_jobs))

# Display the first stored job
if stored_jobs:
    print("\nFirst stored job:")
    print(stored_jobs[0])
