import sqlite3
from pathlib import Path

# Database file location
DB_PATH = Path(__file__).parent / "data" / "jobs.db"
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

def init_db():
    """
    Initialize the SQLite database.

    Creates the jobs table if it does not already exist.
    """

    # Connect to the database
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create the jobs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_id TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            employer TEXT,
            description TEXT,
            location TEXT,
            salary_min REAL,
            salary_max REAL,
            posted_date TEXT,
            link TEXT NOT NULL
        )
    ''')

    # Commit changes and close connection
    conn.commit()
    conn.close()

def upsert_jobs(jobs):
    """
    Insert new job postings or update existing ones.

    Parameters:
        jobs: List of standardized job dictionaries.

    Returns:
        Number of successfully processed jobs.
    """

    counter = 0

    # Connect to the database
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Loop through the provided jobs
    for job in jobs:
        # Insert new job or update existing job based on source ID
        cursor.execute('''
            INSERT INTO jobs (source_id, title, employer, description, 
                location, salary_min, salary_max, posted_date, link)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(source_id)
            DO UPDATE SET
                title = excluded.title,
                employer = excluded.employer,
                description = excluded.description,
                location = excluded.location,
                salary_min = excluded.salary_min,
                salary_max = excluded.salary_max,
                posted_date = excluded.posted_date,
                link = excluded.link
        ''', (job["source_id"], job["title"], job["employer"], job["description"], 
              job["location"], job["salary"][0], job["salary"][1], job["posted_date"], job["link"]))
        counter += 1

    # Commit changes and close connection
    conn.commit()
    conn.close()

    return counter

def get_all_jobs():
    """
    Retrieve all stored job postings.

    Returns:
        List of job dictionaries.
    """

    # Connect to the database
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Execute SELECT query
    cursor.execute("SELECT * FROM jobs")

    # Retrieve all rows
    rows = cursor.fetchall()

    # Convert rows into dictionaries
    jobs = []
    for row in rows:
        jobs.append({
            "id": row[0],
            "source_id": row[1],
            "title": row[2],
            "employer": row[3],
            "description": row[4],
            "location": row[5],
            "salary_min": row[6],
            "salary_max": row[7],
            "posted_date": row[8],
            "link": row[9]
        })

    # Close connection
    conn.close()

    # Return results
    return jobs