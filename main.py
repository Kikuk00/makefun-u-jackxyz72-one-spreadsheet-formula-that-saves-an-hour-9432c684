"""One Spreadsheet Formula That Saves an Hour.

Writes the entry text to /output/entry.txt (UTF-8). The grader mounts
the code directory read-only, so nothing is written beside this script.
"""

import os

ENTRY = """Google Sheets: Dec totals, 10,000 bank rows, no pivot. A=date B=category C=amount from row 2; paste in empty cell:
=QUERY(A2:C10001,"select B, sum(C) where A >= date '2026-12-01' and A < date '2027-01-01' and B is not null group by B order by sum(C) desc label B 'Category', sum(C) 'Dec total'",0)
Example A|B|C:
2026-12-03|Rent|1200
2026-12-05|Food|84.5
2026-12-09|Food|15.5
2026-12-12|Food|-20
2026-11-30|Rent|1200
2026-12-15||999
Returns:
Category|Dec total
Rent|1200
Food|80
Nov + blank-category excluded; Food 84.5+15.5-20=80.
When: month-end close - paste export, sorted totals appear; no pivot rebuild, no SUMIF per category, no scanning 10,000 rows. That hour is yours.
Checklist: A real dates only (ISNUMBER(A2)=TRUE, else DATEVALUE). C numbers only, not "$1,200": VALUE(SUBSTITUTE(SUBSTITUTE(C2,"$",""),",","")). Extend range past row 10001 if needed. New month: move both dates; "<1st of next" keeps 31st. #REF!=blocked spill, clear below/right."""


def main() -> None:
    # Gate self-check: 1-1000 characters, not only white space.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
