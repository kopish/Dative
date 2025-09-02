import re
import pandas as pd
import pymorphy3
import xlwings as xw
import pandas as pd

# ================== Excel ====================
FILE_XLSM  = r"D:\KOVAL\1\VBA.xlsm"     # <-- твій файл з даними
OUTPUT_XLSX = r"D:\KOVAL\1\VBA.xlsm"  # <-- куди зберегти результат
SHEET_NAME  = "toDative"                       # <-- назва аркуша (sheet)
SRC_COL     = "ПІБ"                        # <-- звідки брати дані
DST_COL     = "ПІБ_Давальний"                  # <-- куди писати результат

morph = pymorphy3.MorphAnalyzer(lang="uk")

# ----------------- допоміжні -----------------
def keep_case(src: str, dst: str) -> str:
    """Зберігає регістр слова."""
    if src.isupper():
        return dst.upper()
    if src[0].isupper():
        return dst.capitalize()
    return dst

def add_suf(w: str, suf: str) -> str:
    return keep_case(w, w + suf)

def rep_end(w: str, old: str, new: str) -> str:
    return keep_case(w, w[:-len(old)] + new)

# ------- винятки ----------------------------
UNCHANGEABLE = {
    # незмінювані/іншомовні прізвища (доповнюй за потреби)
    "фрунзе", "дюма", "шевальє", "гюго"
}

# ІМЕНА-ВИНЯТКИ → давальний (ділова форма з -у/-ю)
NAME_EXC = {
    "андрій": "андрію",
    "василь": "василю",
    "віталій": "віталію",
    "григорій": "григорію",
    "денис": "денису",
    "дмитро": "дмитру",
    "євген": "євгену",
    "захар": "захару",
    "іван": "івану",
    "ігор": "ігору",
    "кирил": "кирилу", "кирила": "кирилу", "кирило": "кирилу",
    "микола": "миколі",
    "михайло": "михайлу",
    "олег": "олегу",
    "олександр": "олександру",
    "олексій": "олексію",
    "павло": "павлу",
    "петро": "петру",
    "роман": "роману",
    "сергій": "сергію",
    "тарас": "тарасу",
    "юрій": "юрію",
    "ярослав": "ярославу",
    # часті по батькові як імена (рідко входить сюди, але хай буде)
    "віктор": "віктору",
    "богдан": "богдану",
    "геннадій": "геннадію",
    "олег": "олегу",
    "владислав": "владиславу",
}

FEMALE_NAME_EXC = {
    "алла": "аллі",
    "анна": "ганні", "ганна": "ганні",
    "вікторія": "вікторії",
    "галина": "галині",
    "дарина": "дарині",
    "євгенія": "євгенії",
    "зоя": "зої",
    "ірина": "ірині", "ірена": "ірині",
    "леся": "лесі",
    "лідія": "лідії",
    "любов": "любові",
    "людмила": "людмилі",
    "марина": "марині",
    "марія": "марії",
    "наталя": "наталії", "наталія": "наталії",
    "оксана": "оксані",
    "олена": "олені",
    "ольга": "ользі",
    "світлана": "світлані",
    "тетяна": "тетяні",
    "юлія": "юлії",
    "ярина": "ярині",
}

def name_exc(w: str) -> str | None:
    lw = w.lower()
    if lw in NAME_EXC:
        return keep_case(w, NAME_EXC[lw])
    if lw in FEMALE_NAME_EXC:
        return keep_case(w, FEMALE_NAME_EXC[lw])
    return None

# ------- по батькові ------------------------
def is_patronymic_male(w: str) -> bool:
    lw = w.lower()
    return lw.endswith(("ович", "евич", "йович"))

def is_patronymic_female(w: str) -> bool:
    lw = w.lower()
    return lw.endswith(("івна", "ївна", "овна", "евна", "євна"))

def dative_patronymic(w: str) -> str:
    if is_patronymic_male(w):
        return add_suf(w, "у")          # Сергійович → Сергійовичу
    if is_patronymic_female(w):
        return rep_end(w, "а", "і")      # Іванівна → Іванівні
    return w

# ------- прізвища (ручні правила) ----------
import re

def dative_surname_fallback(w: str) -> str:
    lw = w.lower()
    is_capitalized = w[0].isupper()

    # Незмінювані
    if lw in UNCHANGEABLE:
        return w

    # -енко, -ко
    if lw.endswith("енко"):       res = rep_end(w, "ко", "ку")        # Самойленко → Самойленку
    elif lw.endswith("ко"):       res = rep_end(w, "ко", "ку")        # Руденко → Руденку
    elif lw.endswith(("ук", "юк", "чук", "щук")):
        res = add_suf(w, "у")                                         # Павлюк → Павлюку
    elif lw.endswith(("як", "чак")):  res = add_suf(w, "у")           # Сорочак → Сорочаку
    elif lw.endswith("ун"):           res = add_suf(w, "у")           # Жарун → Жаруну
    elif lw.endswith("онь"):          res = rep_end(w, "онь", "оню")  # Сивоконь → Сивоконю
    elif lw.endswith(("ов", "ев", "єв", "ін")): res = add_suf(w, "у") # Петров → Петрову
    elif lw.endswith("ець"):          res = rep_end(w, "ець", "цю")   # Березинець → Березинцю
    elif lw.endswith("ць"):           res = rep_end(w, "ць", "цю")    # Стець → Стецю
    elif lw.endswith(("о", "ьо")):    res = rep_end(w, lw[-1], "ові") # Бельо → Бельові
    # Чоловічі прізвища на -а
    elif lw.endswith("ха"):
        res = rep_end(w, "ха", "сі")  # Рубаха → Рубасі
    elif lw.endswith("ка"):
        res = rep_end(w, "ка", "ці")  # Музика → Музиці
    elif lw.endswith("га"):
        res = rep_end(w, "га", "зі")  # Шульга → Шульзі
    elif lw.endswith("ша"):
        res = rep_end(w, "ша", "ші")  # Гриша → Гриші
    elif lw.endswith("жа"):
        res = rep_end(w, "жа", "жі")  # Дорожа → Дорожі
    elif lw.endswith("ча"):
        res = rep_end(w, "ча", "чі")  # Ковальча → Ковальчі

    elif lw.endswith("а"):
        res = rep_end(w, "а", "і")    # Біла → Білій, Лоза → Лозі
    elif lw.endswith("я"):            res = rep_end(w, "я", "ї")      # Ілля → Іллі
    # -ський / -цький / -зький
    elif re.search(r"(ськ|цьк|зьк)ий$", lw): res = rep_end(w, "ий", "ому")
    elif re.search(r"(ськ|цьк|зьк)ій$", lw): res = rep_end(w, "ій", "ому")
    # решта на -ій → -ію
    elif lw.endswith("ій"):           res = rep_end(w, "ій", "ію")    # Єфтемій → Єфтемію
    # решта на -ий → -ому
    elif lw.endswith("ий"):           res = rep_end(w, "ий", "ому")   # Посмітний → Посмітному
    # загальне правило для -й / -ь
    elif lw.endswith(("й", "ь")):     res = rep_end(w, lw[-1], "ю")   # Бій → Бою; Грубечь → Грубечю
    # додаткові випадки
    elif lw.endswith("он"):           res = add_suf(w, "у")           # Гангон → Гангону
    elif lw.endswith("їн"):           res = add_suf(w, "у")           # Стецін → Стеціну
    # чоловіче на приголосний
    elif re.search(r"[бвгґджзйклмнпрстфхцчшщ]$", lw):
        res = add_suf(w, "у")         # Марчук → Марчуку
    else:
        res = w

    # Відновлюємо регістр
    if is_capitalized:
        return res[0].upper() + res[1:]
    else:
        return res

# ------- імена (ручні правила + винятки) ---
def dative_firstname(w: str) -> str:
    # спершу винятки
    exc = name_exc(w)
    if exc:
        return exc

    # пробуємо pymorphy
    p = morph.parse(w)
    if p:
        inf = p[0].inflect({"datv", "sing"})
        if inf and inf.word.lower() != w.lower():
            return keep_case(w, inf.word)

    # фолбек-правила для імен
    lw = w.lower()
    if lw.endswith("а"):  return rep_end(w, "а", "і")
    if lw.endswith("я"):  return rep_end(w, "я", "ї")
    if lw.endswith(("й", "ь")): return rep_end(w, lw[-1], "ю")  # Андрій → Андрію; Василь → Василю
    if lw.endswith("о"):  return rep_end(w, "о", "у")           # Петро → Петру; Михайло → Михайлу
    if re.search(r"[бвгґджзйклмнпрстфхцчшщ]$", lw):
        return add_suf(w, "у")                                  # Віктор → Віктору
    return w

# ------- нормалізація «книжних» форм --------
def normalize_dative_form(w: str, is_patronymic: bool=False) -> str:
    lw = w.lower()
    if is_patronymic:
        if lw.endswith("овичеві"): return rep_end(w, "овичеві", "овичу")
        if lw.endswith("евичеві"): return rep_end(w, "евичеві", "евичу")
        if lw.endswith("йовичеві"):return rep_end(w, "йовичеві", "йовичу")
        return w
    # для ПІБ (прізвища/імена) зводимо -ові/-еві/-єві до -у/-ю
    if lw.endswith("ові"): return rep_end(w, "ові", "у")
    if lw.endswith("еві"): return rep_end(w, "еві", "ю")
    if lw.endswith("єві"): return rep_end(w, "єві", "ю")
    return w

# ------- відмінювання одного слова ----------
def decline_word_datv(tok: str, role: str) -> str:
    """
    role: 'surname' | 'name' | 'patro' | 'other'
    """
    # ініціали не чіпаємо
    if re.fullmatch(r"[А-ЯІЇЄҐ]\.", tok):
        return tok

    if role == "patro":
        return keep_case(tok, dative_patronymic(tok))

    if role == "surname":
        # 1) pymorphy
        p = morph.parse(tok)
        if p:
            inf = p[0].inflect({"datv", "sing"})
            if inf and inf.word.lower() != tok.lower():
                return keep_case(tok, normalize_dative_form(inf.word))
        # 2) ручні правила
        return dative_surname_fallback(tok)

    if role == "name":
        # імена мають свій фолбек + винятки
        res = dative_firstname(tok)
        return keep_case(tok, normalize_dative_form(res))

    # інші слова
    p = morph.parse(tok)
    if p:
        inf = p[0].inflect({"datv", "sing"})
        if inf and inf.word.lower() != tok.lower():
            return keep_case(tok, normalize_dative_form(inf.word))
    return dative_surname_fallback(tok)

# ------- повний рядок -----------------------
def decline_full_pib_datv(line: str) -> str:
    tokens = line.split()
    n = len(tokens)
    out = []
    for i, t in enumerate(tokens):
        if i == 0:
            role = "surname"
        elif i == n - 1 and (is_patronymic_male(t) or is_patronymic_female(t)):
            role = "patro"
        elif i == 1:
            role = "name"
        else:
            role = "other"
        out.append(decline_word_datv(t, role))
    return " ".join(out)

# ================== Excel ====================
# Відкриваємо Excel (файл з макросами)
app = xw.App(visible=False)   # можна visible=True, щоб бачити роботу
wb = app.books.open(FILE_XLSM)

try:
    ws = wb.sheets[SHEET_NAME]

    # Читаємо всю таблицю у DataFrame
    df = ws.range("A1").options(pd.DataFrame, expand="table").value

    # Перевіряємо наявність стовпця
    if SRC_COL not in df.columns:
        raise ValueError(f"На аркуші '{SHEET_NAME}' немає стовпця '{SRC_COL}'")

    # Додаємо/оновлюємо стовпець
    df[DST_COL] = df[SRC_COL].astype(str).apply(decline_full_pib_datv)

    # Записуємо назад у той самий аркуш (заголовки включно)
    ws.range("A1").options(index=False).value = df

    # Зберігаємо (макроси залишаться!)
    wb.save()
finally:
    wb.close()
    app.quit()

print("✅ Дані оновлено, файл з макросами збережено без втрати VBA")