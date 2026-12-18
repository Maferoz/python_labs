from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def validate_student(rec):
    """Проверяет запись. Если что-то не так - ValueError."""
    if not isinstance(rec, dict):
        raise ValueError("запись должна быть словарём")

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError(f"неверный набор ключей: {list(rec)}")

    # fio и group - непустые строки
    for key in ("fio", "group"):
        if not isinstance(rec[key], str) or rec[key].strip() == "":
            raise ValueError(f"{key}: нужна непустая строка")

    # дата: сначала формат, потом существование
    text = rec["birthdate"]
    if not isinstance(text, str) or len(text) != 10 or text[4] != "-" or text[7] != "-":
        raise ValueError(f"birthdate: нужен формат YYYY-MM-DD, получено {text!r}")
    try:
        birthdate = date.fromisoformat(text)
    except ValueError:
        raise ValueError(f"birthdate: такой даты нет: {text!r}")
    if birthdate > date.today():
        raise ValueError(f"birthdate: дата в будущем: {text!r}")

    # gpa: число от 0 до 5 (True и False числами не считаем)
    gpa = rec["gpa"]
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError(f"gpa: нужно число, получено {gpa!r}")
    if not (0 <= gpa <= 5):
        raise ValueError(f"gpa: должен быть от 0 до 5, получено {gpa}")


def make_student(fio, birthdate, group, gpa):
    """Создаёт проверенную запись о студенте."""
    rec = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}
    validate_student(rec)
    rec["gpa"] = float(gpa)
    return rec


def student_age(rec, today=None):
    """Количество полных лет на дату today."""
    if today is None:
        today = date.today()
    birthdate = date.fromisoformat(rec["birthdate"])
    age = today.year - birthdate.year
    # если в этом году день рождения ещё не наступил, вычитаем 1
    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age = age - 1
    return age


def years_word(age):
    """Подбирает слово: год, года или лет."""
    if 11 <= age % 100 <= 14:
        return "лет"
    if age % 10 == 1:
        return "год"
    if 2 <= age % 10 <= 4:
        return "года"
    return "лет"


def format_student(rec):
    """Строка вида: Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30"""
    parts = rec["fio"].split()
    name = parts[0]
    initials = ""
    for part in parts[1:]:
        initials = initials + part[0].upper() + "."
    if initials:
        name = name + " " + initials

    age = student_age(rec)
    return f"{name} ({rec['group']}), {age} {years_word(age)}, GPA {rec['gpa']:.2f}"


def student_to_dict(rec):
    """Возвращает копию записи для сохранения."""
    validate_student(rec)
    return rec.copy()


def student_from_dict(d):
    """Создаёт запись из словаря, лишние ключи отбрасывает."""
    if not isinstance(d, dict):
        raise ValueError("запись должна быть словарём")
    for key in STUDENT_FIELDS:
        if key not in d:
            raise ValueError(f"нет поля {key}")

    # из CSV gpa приходит строкой, переводим в число
    gpa = d["gpa"]
    if isinstance(gpa, str):
        try:
            gpa = float(gpa)
        except ValueError:
            raise ValueError(f"gpa: нужно число, получено {gpa!r}")

    return make_student(d["fio"], d["birthdate"], d["group"], gpa)


def update_student(rec, **fields):
    """Возвращает новую запись с изменёнными полями."""
    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(key)
    new_rec = rec.copy()
    new_rec.update(fields)
    validate_student(new_rec)
    new_rec["gpa"] = float(new_rec["gpa"])
    return new_rec
