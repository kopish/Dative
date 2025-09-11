import pytest
from ukname_declensor.declensor import decline


def test_decline_examples():
	assert decline("Коваль Іван Петрович", case="gen") == "Коваля Івана Петровича"
	assert decline("Шевченко", case="gen", part="last", gender="m") == "Шевченка"
	row = decline("Коваль Іван", case="all")
	assert isinstance(row, list) and len(row) == 7


def test_vocatives():
	assert decline("Олег", case="voc", part="first") == "Олеже"
	assert decline("Іван", case="voc", part="first") == "Іване"

