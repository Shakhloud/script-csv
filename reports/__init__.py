"""Модуль отчётов."""

from .base import BaseReport
from .median_coffee import MedianCoffeeReport

__all__ = ["BaseReport", "MedianCoffeeReport"]

# Реестр доступных отчётов
REPORTS = {
    "median-coffee": MedianCoffeeReport,
}


def get_report(name: str) -> BaseReport:
    """Получить экземпляр отчёта по имени."""
    if name not in REPORTS:
        available = ", ".join(REPORTS)
        raise ValueError(f"Неизвестный отчёт '{name}'. Доступные: {available}")
    return REPORTS[name]()
