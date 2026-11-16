# Changelog

This file records differences between the original Project 1A design and the completed implementation.

## Differences from Project 1A

### Search filters were not implemented

The original design included the possibility of filtering job results, such as by job title, location, or salary. These search filters were not included in the final implementation.

**Reason:** The project was kept focused on its main purpose: extracting keywords from a resume, comparing them with available job postings, and ranking the best matches. Leaving out the additional filters kept the application more concrete and reduced the number of features and possible sources of errors that needed to be implemented and tested.

### No major architecture changes

The overall architecture remained consistent with the Project 1A design. The completed application uses a Flask web interface, a SQLite database for job postings, the Adzuna API for collecting postings, and separate modules for resume processing, keyword extraction, and job matching.

No architecture diagram was added because the architecture did not materially change from the original design.

## Final implementation notes

- Resume uploads support PDF and DOCX files.
- Job postings are collected separately and stored in SQLite; uploading a resume does not trigger an Adzuna API request.
- Matching uses keyword frequency and a weighted score, with job descriptions contributing 80% and job titles contributing 20%.
- The application displays up to five top-ranked job matches.
- The application can be run locally with Flask or in a Docker container.
