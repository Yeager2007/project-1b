
from keyword_extractor import extract_keywords
from job_matcher import get_top_matches

# Sample resume text for testing
resume_text = """
Python programming
Software development
Database management
SQL
Java
Problem solving
Web development
"""

# Extract resume keywords
resume_keywords = extract_keywords(resume_text)

print("Resume keywords:")
print(resume_keywords)

# Find the top five matching jobs
matches = get_top_matches(resume_keywords, top_n=5)

# Display the results
print("\nTop Job Matches:")

if not matches:
    print("No jobs found in the database.")

else:
    for i, job in enumerate(matches, start=1):
        print(f"\n{i}. {job['title']}")
        print("Employer:", job["employer"])
        print("Location:", job["location"])
        print("Match Score:", f"{job['match_score'] * 100:.1f}%")
        print("Matched Keywords:", ", ".join(job["matched_keywords"]))
        print("Link:", job["link"])
