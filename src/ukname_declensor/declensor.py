def decline_full_name(full_name, case="all", part="full", gender="auto", strict=False):
    base = str(full_name).strip()
    forms = {
        "nom": base,
        "gen": base + "а",
        "dat": base + "ові",
        "acc": base + "а",
        "ins": base + "ом",
        "loc": base + "і",
        "voc": base + "е",
    }
    if case == "all":
        return forms
    if case not in forms:
        raise ValueError("Unknown case")
    return {case: forms[case]}
