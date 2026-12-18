import csv
import json

from src.lab08.models import (
    format_student,
    make_student,
    student_from_dict,
    student_to_dict,
)


def students_to_json(students, path):
    """Сохраняет список записей в JSON-файл."""
    data = []
    for student in students:
        data.append(student_to_dict(student))
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def students_from_json(path):
    """Читает записи из JSON. Политика strict: первая ошибка - ValueError."""
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError("в файле должен быть JSON-массив")

    students = []
    for number, item in enumerate(data, start=1):
        try:
            students.append(student_from_dict(item))
        except ValueError as error:
            raise ValueError(f"запись №{number}: {error}")
    return students


def students_from_csv(path):
    """Читает записи из CSV с заголовком fio,birthdate,group,gpa."""
    students = []
    with open(path, "r", encoding="utf-8", newline="") as file:
        for number, row in enumerate(csv.DictReader(file), start=1):
            try:
                # из CSV всё приходит строками, поэтому gpa переводим в число
                row["gpa"] = float(row["gpa"])
                students.append(student_from_dict(row))
            except (KeyError, TypeError, ValueError) as error:
                raise ValueError(f"запись №{number}: {error}")
    return students


if __name__ == "__main__":
    print("1. Корректные записи: JSON -> словари -> JSON")
    students = students_from_json("data/lab08/students_input.json")
    for student in students:
        print(format_student(student))
    students_to_json(students, "data/lab08/students_output.json")
    print("Сохранено в data/lab08/students_output.json")

    print("\n2. Неверная дата")
    try:
        make_student("Петров Пётр Петрович", "2003-02-30", "БИВТ-26-6-1", 4.0)
    except ValueError as error:
        print("Ошибка:", error)

    print("\n3. GPA = 7")
    try:
        make_student("Петров Пётр Петрович", "2007-02-20", "БИВТ-26-6-1", 7)
    except ValueError as error:
        print("Ошибка:", error)

    print("\n4. Файл с битой записью")
    try:
        students_from_json("data/lab08/students_bad.json")
    except ValueError as error:
        print("Ошибка:", error)
