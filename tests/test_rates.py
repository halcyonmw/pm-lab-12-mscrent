"""Сверка публикации с обезличенным срезом без использования готовых средних."""

import csv
import importlib.util
import statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_rates", ROOT / "scripts" / "build_rates.py")
rates = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(rates)


def test_published_comparison_matches_snapshot():
    html = rates.render()
    assert rates.TARGET.read_text(encoding="utf-8") == html
    assert html.count('<th scope="row">') == 45
    assert html.count("Малая выборка") == 6
    groups = defaultdict(list)
    with (rates.TABLES / "rent.csv").open(encoding="utf-8") as file:
        for record in csv.DictReader(file):
            groups[record["key"], record["rooms"]].append(float(record["price_rub"]))
    assert len(groups) == 45
    assert sum(map(len, groups.values())) == 4047
    assert sum(len(v) for (_, rooms), v in groups.items() if rooms == "1") == 1828
    for row in rates.read_table("segments.csv"):
        values = groups[row["key"], row["rooms"]]
        assert int(row["n"]) == len(values)
        if len(values) >= 30:
            assert abs(float(row["mean"]) - statistics.mean(values)) <= 0.00501
            assert float(row["median"]) == statistics.median(values)
        else:
            assert not row["mean"] and not row["median"]


def test_minimum_group_size():
    rows = [
        {"key": "a", "n": "29", "median": "", "mean": ""},
        {"key": "b", "n": "30", "median": "35000", "mean": "37000"},
    ]
    text = rates.panel(1, rows, {"a": "A", "b": "Б"})
    assert text.count("Малая выборка") == 1
    assert "35 000" in text and "37 000" in text
    assert "1 из 2" in text
