```mermaid
classDiagram
    direction TB

    class App {
        +home()
        +upload()
    }

    class Main {
        +main()
        +display_results(matches)
    }

    class MatchingPipeline {
        +match_resume_file(file_path)
    }

    class ResumeProcessor {
        +validate_resume_file(file_path)
        +process_resume(file_path)
    }

    class KeywordExtractor {
        +load_stop_words()
        +clean_text(text)
        +extract_keywords(text)
    }

    class JobMatcher {
        +calculate_match_score(resume_keywords, job_keywords)
        +find_matched_keywords(resume_keywords, job_keywords)
        +rank_jobs(resume_keywords, jobs)
    }

    class Database {
        +get_all_jobs()
    }

    class JobCollector {
        +normalize_job(job)
        +extract_job_information(job)
    }

    class AdzunaAPI {
        +job posting data
    }

    class SQLiteDatabase {
        +stored job postings
    }

    App ..> MatchingPipeline : calls
    Main ..> MatchingPipeline : calls

    MatchingPipeline ..> ResumeProcessor : processes resume
    MatchingPipeline ..> KeywordExtractor : extracts keywords
    MatchingPipeline ..> Database : retrieves jobs
    MatchingPipeline ..> JobMatcher : ranks jobs

    Database ..> SQLiteDatabase : reads postings
    JobCollector ..> AdzunaAPI : retrieves postings
    JobCollector ..> Database : stores postings
```