# ЛР8. Модель данных без классов

## Запись Student
Словарь с ключами `STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")`.

| Поле | Тип | Требование |
|---|---|---|
| fio | str | непустая строка |
| birthdate | str | YYYY-MM-DD, дата существует и не в будущем |
| group | str | непустая строка |
| gpa | float | от 0 до 5 (int приводится к float) |

## Функции
| Функция | Что делает |
|---|---|
| `make_student` | создаёт запись и проверяет её |
| `validate_student` | проверяет ключи и значения, при ошибке `ValueError` |
| `student_age` | считает полные годы на дату |
| `format_student` | выводит запись строкой с инициалами |
| `student_to_dict` | проверяет запись и возвращает копию |
| `student_from_dict` | берёт нужные ключи, переводит `gpa` из строки в число и создаёт запись |
| `update_student` | возвращает новую запись с изменениями, старую не меняет |
| `students_to_json` | сохраняет список записей в JSON |
| `students_from_json` | читает и проверяет записи из JSON |
| `students_from_csv` | читает CSV, `gpa` переводится в `float` до проверки |

## Битые записи
Политика **strict**: на первой битой записи возникает `ValueError` с номером записи и причиной.

## Запуск
Из корня репозитория:

```bash
python3 -m src.lab08.serialize
```

## Примеры вызова
```python
from datetime import date
from src.lab08.models import make_student, student_age, update_student

s1 = make_student("Иванов Иван Иванович", "2007-09-20", "БИВТ-26-6-1", 4)
student_age(s1, date(2026, 9, 19))   # 18
s2 = update_student(s1, gpa=4.8)     # s1["gpa"] остался 4.0
```

## JSON до и после
До (`students_input.json`):
```json
{"fio": "Смирнова Анна Сергеевна", "birthdate": "2007-12-20", "group": "БИВТ-26-6-1", "gpa": 5}
```
После (`students_output.json`):
```json
{"fio": "Смирнова Анна Сергеевна", "birthdate": "2007-12-20", "group": "БИВТ-26-6-1", "gpa": 5.0}
```

## Скриншот
![alt text](image.png)
