"""Тесты для CLI."""

import pytest
from pathlib import Path
import tempfile
import csv

from main import load_csv, main


@pytest.fixture
def temp_csv():
    """Временный CSV файл."""
    data = [
        {"student": "А", "date": "2024-01-01", "coffee_spent": "100"},
        {"student": "А", "date": "2024-01-02", "coffee_spent": "300"},
    ]
    path = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", newline="", encoding="utf-8", suffix=".csv", delete=False) as f:
            writer = csv.DictWriter(f, fieldnames=["student", "date", "coffee_spent"])
            writer.writeheader()
            writer.writerows(data)
            path = Path(f.name)
        yield path
    finally:
        if path:
            path.unlink(missing_ok=True)


class TestLoadCsv:
    """Тесты загрузки CSV."""

    def test_single_file(self, temp_csv):
        assert len(load_csv([str(temp_csv)])) == 2

    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            load_csv(["nonexistent.csv"])


class TestMain:
    """Тесты CLI."""

    def test_success(self, temp_csv, capsys):
        assert main(["--files", str(temp_csv), "--report", "median-coffee"]) == 0
        assert "А" in capsys.readouterr().out

    def test_unknown_report(self, temp_csv, capsys):
        assert main(["--files", str(temp_csv), "--report", "unknown"]) == 1

    def test_missing_file(self, capsys):
        assert main(["--files", "nonexistent.csv", "--report", "median-coffee"]) == 1
