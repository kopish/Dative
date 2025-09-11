# ukname_declensor

Simple Ukrainian full-name (ПІБ) declension with Excel UDF integration (Windows, Python 3.10+).

This package provides:
- Minimal rule-based declensor with optional `pymorphy3` backend for better coverage.
- CLI: `ukname-decline`.
- Excel UDFs via xlwings: `=DECLINE_NAME(...)` and convenience wrappers.

Note: The built-in fallback rules are intentionally small. For production-grade accuracy, install the optional morphological backend via `pip install .[morph]`.

## Installation (Windows)

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -e .
# optional for better results
pip install .[morph]
```

## CLI examples

```bat
ukname-decline "Коваль Іван Петрович" --case gen
ukname-decline "Олег Петренко" --case all
```

## Excel UDF (xlwings)

1) Install xlwings add-in:
```bat
pip install xlwings
xlwings addin install
```
2) Use formulas in Excel:
- `=DECLINE_NAME("Коваль Іван Петрович","gen")`
- `=DECLINE_NAME(A2,"all","full","auto","array_row")` → spills 7 cells (NOM..VOC)

If Excel cannot find the module, ensure your active Python environment is used by xlwings and that the project is installed editable (`pip install -e .`). You can also configure the add-in Interpreter settings to point to your environment.

## Limitations
- The fallback rules cover frequent patterns (e.g., indeclinable `-енко/-ко/-о`, simple masculine consonant endings). For full coverage see `pymorphy3` or expand rules.
