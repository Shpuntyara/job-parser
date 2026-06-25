from fetcher import fetch_jobs, parse_job
from exporter import export_to_excel
from config import OUTPUT_FILE


def main() -> None:
    print("Fetching jobs...")
    raw_jobs = fetch_jobs()
    jobs = [parse_job(j) for j in raw_jobs]
    print(f"Found {len(jobs)} jobs")
    export_to_excel(jobs, OUTPUT_FILE)


if __name__ == "__main__":
    main()
