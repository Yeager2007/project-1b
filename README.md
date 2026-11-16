# Resume Job Matcher

## Overview

Resume Job Matcher is a Flask web application that compares an uploaded resume with job postings stored in a SQLite database. It supports PDF and DOCX resumes, extracts keywords, calculates a match score for each job, and displays the five highest-ranked matches.

The application uses the Adzuna API to collect job postings. Job collection is performed separately from resume uploads, so uploading a resume does not make an API request.

## Requirements

- Python 3.12 or later
- pip
- Docker (optional, for running the containerized application)
- Adzuna API credentials (only if you want to collect or refresh job postings)

## Installation

### 1. Get the project files

Clone the repository or download and extract the project files. Open a terminal in the project directory.

### 2. Create and activate a virtual environment

On Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare the job database

The application reads job postings from `data/jobs.db`. If the project database is already populated, you can proceed to running the application.

To collect or refresh job postings, create a `.env` file in the project directory with your Adzuna credentials:

```text
ADZUNA_APP_ID=your_app_id
ADZUNA_APP_KEY=your_app_key
```

Then run:

```bash
python update_jobs.py
```

This script searches for software engineering and application development jobs and stores the results in the SQLite database. You only need to run it when you want to update the available postings. Do not commit your real `.env` file.

## Running the application

With the virtual environment activated, run:

```bash
python app.py
```

Open the following address in your browser:

```text
http://localhost:5000
```

Upload a PDF or DOCX resume and select **Find Matching Jobs**. The application displays up to five matching job postings, including their match scores and links to the original listings.

To stop the local server, press `Ctrl+C` in the terminal.

## Running with Docker

From the project directory, build the image:

```bash
docker build -t job-matcher-container:v1 .
```

Run the container:

```bash
docker run -p 5000:5000 --name job-matcher job-matcher-container:v1
```

Then visit:

```text
http://localhost:5000
```

To stop and remove the container:

```bash
docker stop job-matcher
docker rm job-matcher
```

If you make changes to the project, rebuild the image before running the updated version.

## How matching works

1. The user uploads a PDF or DOCX resume.
2. The application extracts the resume text and identifies its keywords.
3. It retrieves stored job postings from SQLite.
4. It compares the resume keywords with each job's title and description.
5. It calculates a score using an 80% description weight and a 20% title weight.
6. It sorts the postings by score and displays the top five.

Uploaded resume files are processed temporarily and deleted after processing. Resume contents and extracted resume keywords are not saved in the job database.

## Matching limitations

The match score is a keyword-based estimate, not a measure of how likely an applicant is to get a job. The application looks for literal keyword overlap between the resume and each job's title and description. It does not understand context, recognize synonyms, or determine whether a candidate's experience is equivalent to a skill described in a posting. As a result, relevant jobs may receive lower scores when they use different wording, while jobs that repeat resume keywords may receive higher scores.

The score uses an 80% description weight and a 20% title weight. These weights are a simple ranking choice, not a statistically validated formula. In addition, job descriptions returned by the API may be shortened, so they may not contain every qualification or technology listed in the full posting. Some postings also do not provide salary information. The application currently ranks jobs by keyword match rather than filtering them by salary or location.

## Project files

- `app.py` — Flask application and resume-upload route.
- `resume_processor.py` — extracts text from PDF and DOCX files.
- `keyword_extractor.py` — cleans text and extracts keyword frequencies.
- `job_matcher.py` — calculates match scores and ranks job postings.
- `job_collector.py` — retrieves and standardizes postings from Adzuna.
