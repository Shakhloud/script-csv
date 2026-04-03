"""Тесты для отчётов."""

import pytest
from reports import get_report
from reports.median_coffee import MedianCoffeeReport


class TestMedianCoffeeReport:
    """Тесты для MedianCoffeeReport."""

    def test_headers(self):
        """Проверка заголовков."""
        assert MedianCoffeeReport().headers == ["Студент", "Медиана трат"]

    def test_single_student(self):
        """Один студент - медиана совпадает со значением."""
        report = MedianCoffeeReport()
        result = report.generate([
            {"student": "Иванов", "coffee_spent": "100"},
            {"student": "Иванов", "coffee_spent": "300"},
        ])
        assert result[0]["median"] == 200

    def test_multiple_students(self):
        """Несколько студентов - сортировка по убыванию."""
        report = MedianCoffeeReport()
        result = report.generate([
            {"student": "А", "coffee_spent": "100"},
            {"student": "Б", "coffee_spent": "500"},
        ])
        assert result[0]["student"] == "Б"
        assert result[0]["median"] == 500

    def test_even_count(self):
        """Чётное количество значений - среднее двух серединных."""
        report = MedianCoffeeReport()
        result = report.generate([
            {"student": "Тест", "coffee_spent": "100"},
            {"student": "Тест", "coffee_spent": "200"},
            {"student": "Тест", "coffee_spent": "300"},
            {"student": "Тест", "coffee_spent": "400"},
        ])
        assert result[0]["median"] == 250

    def test_empty_data(self):
        """Пустые данные."""
        assert MedianCoffeeReport().generate([]) == []

    def test_get_report_unknown(self):
        """Неизвестный отчёт."""
        with pytest.raises(ValueError, match="Неизвестный отчёт"):
            get_report("unknown")
