```mermaid
classDiagram
    direction TB

    class App {
        <<module>>
        +home()
        +upload()
    }

    class Main {
        <<module>>
        +main()
        +display_results(matches)
    }

    class MatchingPipeline {
        <<module>>
        +match_resume_file(file_path)
    }

    class ResumeProcessor {
        <<module>>
        +validate_resume_file(file_path)
        +process_resume(file_path)
    }

    class KeywordExtractor {
        <<module>>
        +load_stop_words()
        +clean_text(text)
        +extract_keywords(text)
    }

    class JobMatcher {
        <<module>>
        +calculate_match_score(resume_keywords, job_keywords)
        +find_matched_keywords(resume_keywords, job_keywords)
        +rank_jobs(resume_keywords, jobs)
    }

    class Database {
        <<module>>
        +get_all_jobs()
        +init_db()
        +upsert_jobs(jobs)
    }

    class JobCollector {
        <<module>>
        +collect_jobs(query, results_per_page)
        +normalize_job(job)
        +extract_job_information(job)
    }

    class UpdateJobs {
        <<module>>
        +update jobs from Adzuna
    }

    class AdzunaAPI {
        <<external service>>
        +job posting data
    }

    class SQLiteDatabase {
        <<external storage>>
        +stored job postings
    }

    App ..> MatchingPipeline : calls
    Main ..> MatchingPipeline : calls

    MatchingPipeline ..> ResumeProcessor : processes resume
    MatchingPipeline ..> KeywordExtractor : extracts keywords
    MatchingPipeline ..> Database : retrieves postings
    MatchingPipeline ..> JobMatcher : ranks postings

    UpdateJobs ..> JobCollector : collects postings
    UpdateJobs ..> Database : stores postings

    JobCollector ..> AdzunaAPI : requests job data
    Database ..> SQLiteDatabase : reads and writes
```