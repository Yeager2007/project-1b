```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant App
    participant Pipeline as MatchingPipeline
    participant Resume as ResumeProcessor
    participant Keywords as KeywordExtractor
    participant DB as Database
    participant Matcher as JobMatcher

    User->>Browser: Upload resume
    Browser->>App: POST /upload
    App->>App: Check upload and file extension
    App->>App: Save temporary resume file

    App->>Pipeline: match_resume_file(file_path)

    Pipeline->>Resume: process_resume(file_path)
    Resume->>Resume: validate_resume_file(file_path)
    Resume->>Resume: Extract PDF or DOCX text
    Resume-->>Pipeline: Return resume text

    Pipeline->>Keywords: extract_keywords(resume_text)
    Keywords->>Keywords: clean_text(text)
    Keywords->>Keywords: load_stop_words()
    Keywords-->>Keywords: Return cleaned keyword frequencies
    Keywords-->>Pipeline: Return sorted resume keywords

    Pipeline->>DB: get_all_jobs()
    DB-->>Pipeline: Return stored job postings

    Pipeline->>Matcher: rank_jobs(resume_keywords, jobs)
    Matcher->>Matcher: extract_job_keywords(description)
    Matcher->>Keywords: extract_keywords(job description)
    Keywords-->>Matcher: Return job description keywords
    Matcher->>Keywords: extract_keywords(job title)
    Keywords-->>Matcher: Return title keywords
    Matcher->>Matcher: Calculate scores and matched keywords
    Matcher-->>Pipeline: Return ranked matches

    Pipeline-->>App: Return matches
    App->>App: Render results.html
    App-->>Browser: Return results page
    Browser-->>User: Display matching jobs

    App->>App: Delete temporary resume file
```