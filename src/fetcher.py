import requests
from config import REMOTIVE_API_URL, SEARCH_QUERY, MAX_JOBS


def fetch_jobs() -> list[dict]:
    response = requests.get(
        REMOTIVE_API_URL,
        params={"search": SEARCH_QUERY, "limit": MAX_JOBS},
        timeout=10,
    )
    response.raise_for_status()
    return response.json().get("jobs", [])


def parse_job(job: dict) -> dict:
    return {
        "title":    job.get("title", ""),
        "company":  job.get("company_name", ""),
        "category": job.get("category", ""),
        "salary":   job.get("salary", "Not specified"),
        "location": job.get("candidate_required_location", "Worldwide"),
        "url":      job.get("url", ""),
        "date":     (job.get("publication_date") or "")[:10],
    }
