import xlwings as xw
from .declensor import decline_full_name

@xw.func
@xw.ret(expand="right")
def DECLINE_NAME(name_text, case="all", part="full", gender="auto", output_format="array_row", strict=False):
	try:
		forms = decline_full_name(name_text, case=case, part=part, gender=gender, strict=bool(strict))
	except Exception as e:
		return f"#ERROR: {e}"

	if case == "all":
		order = ["nom", "gen", "dat", "acc", "ins", "loc", "voc"]
		row = [forms.get(c, "") for c in order]
		return row if output_format == "array_row" else [[v] for v in row]
	else:
		return forms.get(case, "")
