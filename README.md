# Job Parser — Remote Jobs to Excel

Fetches remote job listings from Remotive API and exports them to a formatted Excel file.

## Stack
- Python 3.10+
- requests
- openpyxl

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
cd src
python main.py
```

Output: `jobs.xlsx` in the `src/` folder.

## Configuration

Edit `src/config.py`:
- `SEARCH_QUERY` — keyword to search (e.g. "python", "javascript", "devops")
- `MAX_JOBS` — max number of results

## Project Structure
```
src/
  main.py      — entry point
  fetcher.py   — API calls and data parsing
  exporter.py  — Excel export with formatting
  config.py    — settings
requirements.txt
```
