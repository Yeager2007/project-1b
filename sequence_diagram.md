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
    App->>App: Validate upload and file extension
    App->>App: Save temporary resume file

    App->>Pipeline: match_resume_file(file_path)

    Pipeline->>Resume: process_resume(file_path)
    Resume->>Resume: validate_resume_file(file_path)
    Resume->>Resume: Extract PDF or DOCX text
    Resume-->>Pipeline: Return resume text

    Pipeline->>Keywords: extract_keywords(resume_text)
    Keywords->>Keywords: Load stop words
    Keywords->>Keywords: Clean text and count keywords
    Keywords-->>Pipeline: Return resume keywords

    Pipeline->>DB: get_all_jobs()
    DB-->>Pipeline: Return stored job postings

    Pipeline->>Matcher: rank_jobs(resume_keywords, jobs)
    Matcher->>Matcher: Calculate scores and rank postings
    Matcher-->>Pipeline: Return ranked matches

    Pipeline-->>App: Return matches
    App->>App: Render results.html
    App-->>Browser: Return results page
    Browser-->>User: Display matching jobs

    App->>App: Delete temporary resume file
```