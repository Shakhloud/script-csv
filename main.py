"""CLI для генерации отчётов из CSV данных студентов."""

import argparse
import csv
import sys
from pathlib import Path
from typing import List, Dict

from tabulate import tabulate

from reports import get_report


def load_csv(paths: List[str]) -> List[Dict]:
    """Загрузка и объединение данных из CSV файлов."""
    data = []
    for path in paths:
        p = Path(path)
        if not p.exists():
            raise FileNotFoundError(f"Файл не найден: {path}")
        with p.open(newline="", encoding="utf-8") as f:
            data.extend(list(csv.DictReader(f)))
    return data


def main(argv: List[str] | None = None) -> int:
    """Точка входа CLI."""
    parser = argparse.ArgumentParser(description="Генератор отчётов по данным студентов")
    parser.add_argument("--files", nargs="+", required=True, help="Пути к CSV файлам")
    parser.add_argument("--report", required=True, help="Название отчёта (например, median-coffee)")
    args = parser.parse_args(argv)

    try:
        data = load_csv(args.files)
    except FileNotFoundError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1

    try:
        report = get_report(args.report)
    except ValueError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1

    result = report.generate(data)
    table = [[row["student"], row["median"]] for row in result]
    print(tabulate(table, headers=report.headers, tablefmt="grid"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
