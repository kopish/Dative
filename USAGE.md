## Excel UDFs (xlwings)

- `=DECLINE_NAME(A2, "all", "full", "auto", "array_row")` spills 7 cases.
- `=NAME_VOC("Олег")` → `Олеже`.
- `=DECLINE_LAST("Шевченко","gen","m")` → `Шевченка`.

Install xlwings add-in (one time):
1. `python -c "import xlwings as xw; xw.addin()"`
2. Enable macros and trust the add-in in Excel.
3. Ensure Python environment is active; set PYTHONPATH to include `src` if needed.

## CLI

- Single: `ukname-decline "Коваль Іван Петрович" --case gen`
- Batch: `ukname-decline --input names.csv --column full_name --all-cases --output out.csv --delimiter ";"`

## Notes

- Apostrophes are normalized to U+02BC internally.
- Outputs preserve capitalization and hyphens.

