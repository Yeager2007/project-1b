
import pytest
from job_matcher import (
    extract_job_keywords,
    calculate_match_score,
    find_matched_keywords,
    rank_jobs
)


# Test scoring when all resume keywords match
def test_calculate_match_score_full_match():
    keywords = {"python": 1, "machine learning": 1, "data analysis": 1}
    job_keywords = {"python": 1, "machine learning": 1, "data analysis": 1}
    score = calculate_match_score(keywords, job_keywords)
    assert score == 1.0


# Test scoring when only some resume keywords match
def test_calculate_match_score_partial_match():
    keywords = {"python": 1, "machine learning": 1, "data analysis": 1}
    job_keywords = {"python": 1, "data visualization": 1}
    score = calculate_match_score(keywords, job_keywords)
    assert score == 1 / 3  # Only "python" matches


# Test scoring when no keywords match
def test_calculate_match_score_no_match():
    keywords = {"python": 1, "machine learning": 1, "data analysis": 1}
    job_keywords = {"java": 1, "c++": 1, "javascript": 1}
    score = calculate_match_score(keywords, job_keywords)
    assert score == 0.0


# Test finding keywords shared by resume and job
def test_find_matched_keywords():
    keywords = {"python": 1, "machine learning": 1, "data analysis": 1}
    job_keywords = {"python": 1, "data visualization": 1}
    matched = find_matched_keywords(keywords, job_keywords)
    assert matched == ["python"]


# Test extracting keywords from a job description
def test_extract_job_keywords():
    description = "Python developer; experience in AI and data analysis."
    keywords = extract_job_keywords(description)
    expected_keywords = {"python": 1, "developer": 1, "ai": 1, "data": 1, "analysis": 1}
    assert keywords == expected_keywords


# Test that jobs are ranked from highest to lowest score
def test_rank_jobs_orders_by_score():
    jobs = [
        {"title": "Job A", "description": "Python, C++"},
        {"title": "Job B", "description": "Java, development"},
        {"title": "Job C", "description": "AI, C"}
    ]
    resume_keywords = {"python": 1, "c++": 1, "ai": 1}
    ranked_jobs = rank_jobs(resume_keywords, jobs)
    assert [job["title"] for job in ranked_jobs] == [
        "Job A",
        "Job C",
        "Job B"
    ]


# Test that rank_jobs() returns only top_n jobs
def test_rank_jobs_limits_results():
    jobs = [
        {"title": "Job A", "description": "Python, C++"},
        {"title": "Job B", "description": "Java, development"},
        {"title": "Job C", "description": "AI, C"}
    ]
    resume_keywords = {"python": 1, "c++": 1, "ai": 1}
    ranked_jobs = rank_jobs(resume_keywords, jobs, top_n=2)
    assert [job["title"] for job in ranked_jobs] == ["Job A", "Job C"]


# Test ranking with an empty job list
def test_rank_jobs_empty_list():
    jobs = []
    resume_keywords = {"python": 1, "c++": 1, "ai": 1}
    ranked_jobs = rank_jobs(resume_keywords, jobs, top_n=2)
    assert ranked_jobs == []
