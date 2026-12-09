

# Refactoring Report

## Overview

For Project 2, I refactored the Resume Job Matcher to improve separation of responsibilities, reduce dependencies between modules, and make the application easier to test and maintain.

The existing application already had separate modules for resume processing, keyword extraction, job collection, database access, and matching. Rather than redesigning the entire application, I made targeted changes to address areas where individual functions were handling too many responsibilities or were too tightly connected to other components.

The main principles applied were:

- **Single Responsibility Principle (SRP)**
- **Dependency Inversion Principle (DIP)**

## 1. Single Responsibility Principle (SRP)

### Problem in the Original Design

Some functions handled multiple steps of a process. For example, resume processing included file validation and text extraction, while keyword processing combined text cleaning, stop-word handling, and keyword extraction.

This made individual functions harder to understand, test, and modify independently.

### Changes Made

I separated distinct responsibilities into smaller functions.

In `resume_processor.py`, file validation was moved into `validate_resume_file()`. The `process_resume()` function now coordinates validation and text extraction rather than performing all of the validation logic itself.

In `keyword_extractor.py`, stop-word loading was separated into `load_stop_words()`. Text cleaning and keyword-frequency extraction remain in their own functions, while `extract_keywords()` handles the extraction workflow and returns the results in frequency order.

### Before

Resume processing handled validation and extraction together:

```python
def process_resume(file_path):
    # Check file and extension
    # Validate resume
    # Extract PDF or DOCX text
    # Check extracted text
    # Return text
```

### After

Validation and extraction have separate responsibilities:

```python
def validate_resume_file(file_path):
    # Check that the file exists and is supported
    return True

def process_resume(file_path):
    if not validate_resume_file(file_path):
        raise ValueError("Invalid resume file")

    # Extract text based on file type
    # Check that extracted text is readable
    return extracted_text
```

This separation allows file validation to be tested independently and keeps the main processing function easier to follow.

## 2. Dependency Inversion Principle (DIP)

### Problem in the Original Design

The job matcher was responsible for retrieving job postings from the database as well as calculating match scores and ranking results.

This tied the matching logic directly to the database implementation. It made the matcher harder to test with different job data and meant that ranking tests could depend on database setup.

The Adzuna job collector also made external HTTP requests directly, which made testing it without contacting the real API more difficult.

### Changes Made

The job matcher now receives job postings as an argument instead of retrieving them directly from the database. Database access is handled by the matching pipeline, which passes the retrieved jobs to the matcher.

The job collector also accepts an injectable request function, allowing tests to provide a mock requester that returns sample API data instead of making a live HTTP request.

### Before

The matcher retrieved its own database data:

```python
def rank_jobs(resume_keywords):
    jobs = get_all_jobs()

    # Calculate scores and rank jobs
    return ranked_jobs
```

### After

The matcher receives the data it needs:

```python
def rank_jobs(resume_keywords, jobs):
    # Calculate scores and rank the supplied jobs
    return ranked_jobs
```

The matching pipeline coordinates the process:

```python
def match_resume_file(file_path):
    resume_text = process_resume(file_path)
    resume_keywords = extract_keywords(resume_text)
    jobs = get_all_jobs()
    matches = rank_jobs(resume_keywords, jobs)
    return matches
```

This reduces coupling between the matcher and the database. The matcher can now be tested using a list of sample jobs without requiring database access.

The injectable request function in the job collector similarly allows the external API dependency to be replaced during testing.

## Testing Improvements

These changes make the application easier to test in smaller units. The test suite covers resume validation and extraction, keyword processing, job scoring and ranking, and job collection behavior.

Mocked external requests allow the API collector to be tested using sample responses without making live requests or requiring Adzuna credentials.

The project includes more than 20 automated test cases and can be tested using:

```bash
python -m pytest -v
```

## Result

The refactoring preserves the application's original purpose and matching approach while improving the organization of the code.

Responsibilities are more clearly separated, the matching logic is less dependent on database access, and external API behavior can be tested independently. These changes make the project easier to maintain and provide a stronger foundation for future improvements.