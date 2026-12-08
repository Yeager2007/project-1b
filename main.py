from database import get_all_jobs
from resume_processor import process_resume
from keyword_extractor import extract_keywords
from job_matcher import rank_jobs


def display_results(matches):
    """
    Display the top job matches.

    Parameters:
        matches: List of ranked job dictionaries.
    """
    if not matches:
        print("No matching jobs found.")
        return

    print("\nTop Job Matches:")
    for job in matches:
        print(f"Title: {job['title']}")
        print(f"Employer: {job['employer']}")
        print(f"Location: {job['location']}")
        print(f"Salary: ${job['salary_min']} - ${job['salary_max']}")
        print(f"Match Score: {job['match_score'] * 100:.1f}%")
        print(f"Matched Keywords: {', '.join(job['matched_keywords'])}")
        print(f"Posting link: {job['link']}")
        print("-" * 40)


def main():
    """
    Main program entry point.
    """

    # Get resume file path
    resume_file_path = input("Enter the path to your resume file: ")

    # Process resume and extract text
    try:
        resume_text = process_resume(resume_file_path.strip())
    except Exception as e:
        print(f"Error processing resume: {e}")
        return

    # Extract resume keywords
    resume_keywords = extract_keywords(resume_text)

    # Fetch jobs from the database
    jobs = get_all_jobs()

    # Find top job matches
    matches = rank_jobs(resume_keywords, jobs)

    # Display results
    display_results(matches)


if __name__ == "__main__":
    main()