# Генератор отчётов по данным студентов

CLI для обработки CSV-файлов с данными о подготовке студентов к экзаменам.

## Запуск

```bash
python main.py --files test_csv/math.csv --report median-coffee
python main.py --files test_csv/math.csv test_csv/physics.csv test_csv/programming.csv --report median-coffee
```

## Пример вывода

```
+-------------------+----------------+
| Студент           | Медиана трат   |
+===================+================+
| Иван Кузнецов     |            700 |
+-------------------+----------------+
| Дмитрий Морозов   |            610 |
+-------------------+----------------+
```

## Архитектура

Проект построен на **паттерне "Фабрика"** с **реестром отчётов**.

```
main.py          → точка входа, CLI (argparse)
    ↓
reports/__init__.py → реестр REPORT_NAMES
    ↓
BaseReport        ← абстрактный базовый класс
    ↑
MedianCoffeeReport → конкретный отчёт
```

**Как работает:**
1. Пользователь передаёт `--report median-coffee`
2. `get_report()` ищет класс в словаре `REPORTS`
3. Создаёт экземпляр и вызывает `generate(data)`
4. Результат выводится через tabulate

**Как добавить новый отчёт:**

```python
# 1. reports/new_report.py
class NewReport(BaseReport):
    @property
    def headers(self):
        return ["Колонка 1", "Колонка 2"]
    
    def generate(self, data):
        # логика отчёта
        return result

# 2. reports/__init__.py
from .new_report import NewReport
REPORTS["new-report"] = NewReport
```

```bash
python main.py --files data.csv --report new-report
```

## Зависимости

- Python 3.10+
- tabulate

```bash
pip install tabulate
```

## Тесты

```bash
pytest
```