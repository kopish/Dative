from ukname_declensor.declensor import decline_fullname


def test_simple_genitive():
	out = decline_fullname("Коваль Іван Петрович", case="gen")
	assert "Коваля" in out


def test_all_cases_shape():
	allc = decline_fullname("Олег Петренко", case="all")
	assert "nom" in allc and "gen" in allc and "voc" in allc


def test_cases_from_prompt():
	assert decline_fullname("КЕЛЕБЕРДА Владислав Олександрович") == "Келеберді Владиславові Олександровичу"
	assert decline_fullname("ВИСТОРОП Микола Миколайович") == "Висторопові Миколі Миколайовичу"
	assert decline_fullname("РУБАХА Євген Васильович") == "Рубасі Євгенові Васильовичу"
	assert decline_fullname("ЧИКУН Петро Петрович") == "Чикуну Петрові Петровичу"
	assert decline_fullname("МАНДАЧ Андрій Миколайович") == "Мандачу Андрієві Миколайовичу"
