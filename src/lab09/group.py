import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student
from src.lab08.models import update_student as change_record


def ensure_storage(path):
    """Создаёт файл с заголовком, если его ещё нет."""
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        save_students(path, [])


def load_students(path):
    """Читает все записи из CSV."""
    students = []
    # utf-8-sig нормально читает и файлы, сохранённые из Excel
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != list(STUDENT_FIELDS):
            raise ValueError("неверный заголовок, нужен: fio,birthdate,group,gpa")

        for row in reader:
            # лишние значения DictReader складывает под ключ None,
            # а вместо недостающих подставляет None
            if None in row or None in row.values():
                raise ValueError(f"строка {reader.line_num}: неверное число колонок")
            try:
                students.append(student_from_dict(row))
            except ValueError as error:
                raise ValueError(f"строка {reader.line_num}: {error}")
    return students


def save_students(path, students):
    """Перезаписывает файл целиком."""
    # сначала проверяем всё, чтобы не испортить файл на середине записи
    for student in students:
        validate_student(student)

    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)


def add_student(path, student):
    """Добавляет студента. Дубликат по ФИО запрещён."""
    validate_student(student)
    students = load_students(path)
    for other in students:
        if other["fio"] == student["fio"]:
            raise ValueError(f"студент уже есть: {student['fio']}")
    students.append(student)
    save_students(path, students)


def get_fio(student):
    return student["fio"]


def get_gpa(student):
    return student["gpa"]


def list_students(path, sort_by=None):
    """Возвращает всех студентов, при желании отсортированных."""
    students = load_students(path)
    if sort_by is None:
        return students
    if sort_by == "fio":
        return sorted(students, key=get_fio)
    if sort_by == "gpa":
        return sorted(students, key=get_gpa)
    raise ValueError(f"нельзя сортировать по {sort_by!r}")


def find_students(path, substr):
    """Ищет подстроку в ФИО без учёта регистра."""
    found = []
    for student in load_students(path):
        if substr.lower() in student["fio"].lower():
            found.append(student)
    return found


def remove_student(path, fio):
    """Удаляет всех с таким ФИО, возвращает количество удалённых."""
    students = load_students(path)
    left = []
    for student in students:
        if student["fio"] != fio:
            left.append(student)
    save_students(path, left)
    return len(students) - len(left)


def update_student(path, fio, **fields):
    """Обновляет первую запись с таким ФИО."""
    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(key)

    students = load_students(path)
    for i in range(len(students)):
        if students[i]["fio"] == fio:
            students[i] = change_record(students[i], **fields)
            save_students(path, students)
            return True
    return False


def stats(path):
    """Статистика по группе."""
    students = load_students(path)

    groups = {}
    gpas = []
    for student in students:
        name = student["group"]
        groups[name] = groups.get(name, 0) + 1
        gpas.append(student["gpa"])

    best = sorted(students, key=get_gpa, reverse=True)[:5]
    top = []
    for student in best:
        top.append({"fio": student["fio"], "gpa": student["gpa"]})

    # если студентов нет, min, max и среднее посчитать нельзя
    min_gpa = max_gpa = avg_gpa = None
    if gpas:
        min_gpa = min(gpas)
        max_gpa = max(gpas)
        avg_gpa = round(sum(gpas) / len(gpas), 2)

    return {
        "count": len(students),
        "min_gpa": min_gpa,
        "max_gpa": max_gpa,
        "avg_gpa": avg_gpa,
        "groups": groups,
        "top_5_students": top,
    }
