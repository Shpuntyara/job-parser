from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


# Header label and dict key kept together — reorder safely
COLUMNS = [
    ("Title",    "title"),
    ("Company",  "company"),
    ("Category", "category"),
    ("Salary",   "salary"),
    ("Location", "location"),
    ("URL",      "url"),
    ("Date",     "date"),
]

HEADER_FILL = PatternFill("solid", fgColor="2B579A")
HEADER_FONT = Font(bold=True, color="FFFFFF")
LINK_FONT   = Font(color="0563C1", underline="single")
COL_WIDTHS  = [40, 25, 20, 20, 20, 50, 12]


def export_to_excel(jobs: list[dict], filepath: str) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Jobs"

    _write_headers(ws)
    _write_rows(ws, jobs)
    _set_column_widths(ws)

    wb.save(filepath)
    print(f"Saved {len(jobs)} jobs → {filepath}")


def _write_headers(ws) -> None:
    for col, (header, _) in enumerate(COLUMNS, start=1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.fill      = HEADER_FILL
        cell.font      = HEADER_FONT
        cell.alignment = Alignment(horizontal="center")


def _write_rows(ws, jobs: list[dict]) -> None:
    for row, job in enumerate(jobs, start=2):
        for col, (_, field) in enumerate(COLUMNS, start=1):
            cell = ws.cell(row=row, column=col, value=job[field])
            if field == "url" and job[field]:
                cell.font = LINK_FONT


def _set_column_widths(ws) -> None:
    for col, width in enumerate(COL_WIDTHS, start=1):
        ws.column_dimensions[get_column_letter(col)].width = width
