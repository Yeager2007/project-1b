from matching_pipeline import match_resume_file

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

    # Get matching jobs
    try:
        matches = match_resume_file(resume_file_path)
    except Exception as e:
        print(f"Error processing resume or finding matches: {e}")
        return

    # Display results
    display_results(matches)


if __name__ == "__main__":
    main()