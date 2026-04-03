"""Базовый класс для всех отчётов."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseReport(ABC):
    """Абстрактный базовый класс для генераторов отчётов."""

    @abstractmethod
    def generate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Генерация данных отчёта из сырых строк CSV.

        Args:
            data: Список словарей, представляющих строки CSV.

        Returns:
            Список словарей с данными отчёта.
        """
        pass

    @property
    @abstractmethod
    def headers(self) -> List[str]:
        """Заголовки колонок отчёта."""
        pass
