import unicodedata
from functools import lru_cache

APOSTROPHES = {"'", "’", "ʼ", "ʹ"}
CANON_APOSTROPHE = "ʼ"


def normalize_text(text: str) -> str:
	if text is None:
		return ""
	text = unicodedata.normalize("NFC", str(text))
	for a in APOSTROPHES:
		if a != CANON_APOSTROPHE:
			text = text.replace(a, CANON_APOSTROPHE)
	text = " ".join(text.split())
	return text


def is_title_case(word: str) -> bool:
	return len(word) > 0 and word[0].isupper() and (len(word) == 1 or word[1:].islower())


def smart_title(text: str) -> str:
	parts = [p for p in text.split(" ")]
	fixed = []
	for tok in parts:
		if tok.isupper():
			fixed.append(tok.capitalize())
		else:
			fixed.append(tok)
	return " ".join(fixed)


@lru_cache(maxsize=10000)
def cached_identity(x: str) -> str:
	return x

