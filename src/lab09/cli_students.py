import argparse
import json
import sys

from src.lab08.models import format_student, student_from_dict
from src.lab09 import group


def make_parser():
    parser = argparse.ArgumentParser(description="База студентов в CSV")
    parser.add_argument("--db", default="data/lab09/students.csv", help="путь к CSV")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="добавить студента")
    add.add_argument("--fio", required=True)
    add.add_argument("--birthdate", required=True)
    add.add_argument("--group", required=True)
    add.add_argument("--gpa", required=True)

    show = commands.add_parser("list", help="список студентов")
    show.add_argument("--sort", choices=["fio", "gpa"])

    find = commands.add_parser("find", help="поиск по ФИО")
    find.add_argument("--q", required=True)

    remove = commands.add_parser("remove", help="удалить по ФИО")
    remove.add_argument("--fio", required=True)

    update = commands.add_parser("update", help="изменить запись")
    update.add_argument("--fio", required=True)
    update.add_argument("--gpa")
    update.add_argument("--group")
    update.add_argument("--birthdate")

    commands.add_parser("stats", help="статистика")
    return parser


def print_students(students):
    if not students:
        print("Ничего не найдено")
    for student in students:
        print(format_student(student))


def run(args):
    group.ensure_storage(args.db)

    if args.command == "add":
        student = student_from_dict(
            {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": args.gpa,
            }
        )
        group.add_student(args.db, student)
        print("Добавлен:", format_student(student))

    elif args.command == "list":
        print_students(group.list_students(args.db, args.sort))

    elif args.command == "find":
        print_students(group.find_students(args.db, args.q))

    elif args.command == "remove":
        count = group.remove_student(args.db, args.fio)
        print("Удалено:", count)

    elif args.command == "update":
        fields = {}
        if args.gpa is not None:
            try:
                fields["gpa"] = float(args.gpa)
            except ValueError:
                raise ValueError(f"gpa: нужно число, получено {args.gpa!r}")
        if args.group is not None:
            fields["group"] = args.group
        if args.birthdate is not None:
            fields["birthdate"] = args.birthdate
        if not fields:
            raise ValueError("укажите, что менять: --gpa, --group или --birthdate")

        if group.update_student(args.db, args.fio, **fields):
            print("Запись обновлена")
        else:
            print("Студент не найден")

    elif args.command == "stats":
        print(json.dumps(group.stats(args.db), ensure_ascii=False, indent=2))


def main():
    args = make_parser().parse_args()
    try:
        run(args)
    except (ValueError, OSError) as error:
        print("Ошибка:", error, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
