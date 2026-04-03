"""Отчёт: медианные траты на кофе."""

import statistics
from collections import defaultdict
from typing import List, Dict, Any

from .base import BaseReport


class MedianCoffeeReport(BaseReport):
    """Отчёт с расчётом медианы трат на кофе по студентам."""

    @property
    def headers(self) -> List[str]:
        return ["Студент", "Медиана трат"]

    def generate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Группирует траты по студентам и вычисляет медиану."""
        spending: Dict[str, List[int]] = defaultdict(list)

        for row in data:
            spending[row["student"]].append(int(row["coffee_spent"]))

        return sorted(
            [{"student": s, "median": statistics.median(v)} for s, v in spending.items()],
            key=lambda x: x["median"],
            reverse=True
        )
