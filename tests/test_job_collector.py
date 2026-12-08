
import pytest
from job_collector import fetch_jobs, extract_job_information, normalize_job


# Test fetch_jobs() using a mocked API response
def test_fetch_jobs_returns_results():
    mocked_jobs = [
        {
            "title": "Software Engineer",
            "employer": "Tech Corp",
            "location": "New York, NY",
            "salary_min": 80000,
            "salary_max": 120000,
            "description": "Develop and maintain software applications.",
            "link": "https://techcorp.com/jobs/123"
        },
        {
            "title": "Data Scientist",
            "employer": "Data Inc.",
            "location": "San Francisco, CA",
            "salary_min": 90000,
            "salary_max": 130000,
            "description": "Analyze data and build predictive models.",
            "link": "https://datainc.com/jobs/456"
        }
    ]

    def mock_requester(url, params, timeout):
        class MockResponse:
            def raise_for_status(self):
                pass

            def json(self):
                return {"results": mocked_jobs}

        return MockResponse()

    jobs = fetch_jobs("software engineer", requester=mock_requester)
    assert len(jobs) == 2
    assert jobs[0]["title"] == "Software Engineer"
    assert jobs[1]["title"] == "Data Scientist"
    assert jobs[0]["employer"] == "Tech Corp"
    assert jobs[1]["employer"] == "Data Inc."


# Test that fetch_jobs() uses the injected requester
def test_fetch_jobs_uses_custom_requester():
    def custom_requester(url, params, timeout):
        class CustomResponse:
            def raise_for_status(self):
                pass

            def json(self):
                return {"results": [{"title": "Custom Job"}]}

        return CustomResponse()

    jobs = fetch_jobs("software developer", requester=custom_requester)
    assert len(jobs) == 1
    assert jobs[0]["title"] == "Custom Job"


# Test that fetch_jobs() raises an error for a failed API response
def test_fetch_jobs_handles_http_error():
    def failing_requester(url, params, timeout):
        class FailingResponse:
            def raise_for_status(self):
                raise Exception("HTTP Error")

            def json(self):
                return {"results": []}

        return FailingResponse()

    with pytest.raises(Exception, match="HTTP Error"):
        fetch_jobs("software developer", requester=failing_requester)

# Test that extract_job_information() correctly extracts fields from a raw job posting
def test_extract_job_information():
    raw_job = {
        "title": "Software Engineer",
        "redirect_url": "https://techcorp.com/jobs/123",
        "salary_min": 80000,
        "salary_max": 120000,
        "id": "123",
        "company": {"display_name": "Tech Corp"},
        "description": "Develop and maintain software applications.",
        "location": {"display_name": "New York, NY"}
    }

    job_info = extract_job_information(raw_job)
    assert job_info["title"] == "Software Engineer"
    assert job_info["link"] == "https://techcorp.com/jobs/123"
    assert job_info["salary_min"] == 80000
    assert job_info["salary_max"] == 120000
    assert job_info["source_id"] == "123"
    assert job_info["employer"] == "Tech Corp"
    assert job_info["description"] == "Develop and maintain software applications."
    assert job_info["location"] == "New York, NY"

# Test normalize_job() with a valid job posting
def test_normalize_job_valid_posting():
    dict_job = {
        "title": "Software Engineer",
        "redirect_url": "https://techcorp.com/jobs/123",
        "salary_min": 80000,
        "salary_max": 120000,
        "id": "123"
    }
    result = normalize_job(dict_job)
    assert result["title"] == "Software Engineer"
    assert result["link"] == "https://techcorp.com/jobs/123"
    assert result["salary"] == (80000, 120000)
    assert result["source_id"] == "123"


# Test normalize_job() with missing required information
def test_normalize_job_invalid_posting():
    dict_job = {
        "title": None,
        "redirect_url": "https://techcorp.com/jobs/123",
        "salary_min": 80000,
        "salary_max": 120000,
        "id": "123"
    }
    result = normalize_job(dict_job)
    assert result is None