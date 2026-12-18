"""Бенчмарки list/deque и list/односвязного списка."""

import csv
import timeit
from pathlib import Path



REPEAT = 3
SIZES = (10_000, 100_000)


def _best_time(timer: timeit.Timer) -> float:
    """Вернуть лучшее время из нескольких независимых запусков."""
    return min(timer.repeat(repeat=REPEAT, number=1))


def bench_queue(n: int) -> tuple[float, float]:
    """Измерить удаление n элементов из list и deque с начала."""
    list_timer = timeit.Timer(
        stmt="while data: data.pop(0)",
        setup=f"data = list(range({n}))",
    )
    deque_timer = timeit.Timer(
        stmt="while data: data.popleft()",
        setup=f"from collections import deque; data = deque(range({n}))",
    )
    return _best_time(list_timer), _best_time(deque_timer)


def bench_prepend(n: int) -> tuple[float, float]:
    """Измерить n вставок в начало list и n вызовов ll_prepend."""
    list_timer = timeit.Timer(
        stmt="for i in range(n): data.insert(0, i)",
        setup=f"data = []; n = {n}",
    )
    linked_list_timer = timeit.Timer(
        stmt="for i in range(n): head = ll_prepend(head, i)",
        setup=(
            "from src.lab10.linked_list import ll_prepend; "
            f"head = None; n = {n}"
        ),
    )
    return _best_time(list_timer), _best_time(linked_list_timer)


def run_benchmarks() -> list[dict]:
    """Выполнить все тесты и вернуть строки для CSV."""
    results = []
    for n in SIZES:
        list_time, deque_time = bench_queue(n)
        results.append(
            {
                "operation": "queue_pop_front",
                "n": n,
                "list_seconds": list_time,
                "deque_or_linked_list_seconds": deque_time,
                "speedup": list_time / deque_time if deque_time else 0.0,
                "other_structure": "deque",
            }
        )

        list_time, linked_time = bench_prepend(n)
        results.append(
            {
                "operation": "insert_at_beginning",
                "n": n,
                "list_seconds": list_time,
                "deque_or_linked_list_seconds": linked_time,
                "speedup": list_time / linked_time if linked_time else 0.0,
                "other_structure": "linked_list",
            }
        )
    return results


def save_csv(results: list[dict], output_path: Path) -> None:
    """Сохранить результаты в CSV-файл."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "operation",
        "n",
        "list_seconds",
        "other_structure",
        "other_seconds",
        "speedup_list_vs_other",
    ]
    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for row in results:
            writer.writerow(
                {
                    "operation": row["operation"],
                    "n": row["n"],
                    "list_seconds": f"{row['list_seconds']:.6f}",
                    "other_structure": row["other_structure"],
                    "other_seconds": f"{row['deque_or_linked_list_seconds']:.6f}",
                    "speedup_list_vs_other": f"{row['speedup']:.2f}",
                }
            )


def print_table(results: list[dict]) -> None:
    """Напечатать результаты в виде таблицы."""
    print(
        f"{'Операция':<23} {'n':>8} {'list, с':>12} "
        f"{'deque / linked list, с':>24} {'Во сколько раз':>17}"
    )
    print("-" * 88)
    for row in results:
        label = (
            "Очередь: pop(0)"
            if row["operation"] == "queue_pop_front"
            else "Вставка в начало"
        )
        print(
            f"{label:<23} {row['n']:>8} {row['list_seconds']:>12.6f} "
            f"{row['deque_or_linked_list_seconds']:>24.6f} {row['speedup']:>16.2f}x"
        )


def main() -> None:
    results = run_benchmarks()
    print_table(results)

    project_root = Path(__file__).resolve().parents[2]
    csv_path = project_root / "data" / "lab10" / "bench.csv"
    save_csv(results, csv_path)
    print(f"\nCSV сохранён: {csv_path.relative_to(project_root)}")


if __name__ == "__main__":
    main()
