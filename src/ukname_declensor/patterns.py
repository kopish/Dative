import regex as re

VOWEL = "аеєиіїоуюяAEЄIІЇОУЮЯ"
CONSONANT = "бвгґджзйклмнпрстфхцчшщБВГҐДЖЗЙКЛМНПРСТФХЦЧШЩ"

RE_END_ENKO = re.compile(r"енк[оО]$", re.I)
RE_END_O = re.compile(r"[оО]$")
RE_END_A = re.compile(r"[аА]$")
RE_END_YA = re.compile(r"[яЯ]$")
RE_END_SOFT = re.compile(r"[ьЬ]$")
RE_END_CONS = re.compile(rf"[{CONSONANT}]$")
RE_HYPHEN = re.compile(r"-")

