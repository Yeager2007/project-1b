from job_collector import collect_jobs
from database import init_db, upsert_jobs

# Search for related software development positions
search_queries = [
    "software engineer",
    "junior software engineer",
    "application developer"
]

# Initialize the database
init_db()

total_collected = 0
total_processed = 0

# Collect and store jobs for each search
for query in search_queries:
    print(f"\nSearching for: {query}")

    jobs = collect_jobs(query, results_per_page=10)
    processed = upsert_jobs(jobs)

    total_collected += len(jobs)
    total_processed += processed

    print(f"Jobs collected: {len(jobs)}")
    print(f"Jobs processed: {processed}")

print("\nUpdate complete!")
print(f"Total jobs collected: {total_collected}")
print(f"Total jobs processed: {total_processed}")
