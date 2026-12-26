"""Проверки на временных файлах. Оригиналы слоёв остаются в data/processed."""

import importlib.util
import shutil
from pathlib import Path

import geopandas as gpd
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_data", ROOT / "scripts" / "validate_data.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


@pytest.fixture
def folder(tmp_path, monkeypatch):
    monkeypatch.setattr(validator, "PROCESSED", tmp_path)
    return tmp_path


def test_empty_delivery_is_not_valid(folder, capsys):
    assert validator.main() == 1
    message = capsys.readouterr().out
    assert "districts" in message and "reference" in message


def test_duplicate_is_reported_and_clean_layer_passes(folder, capsys):
    original = ROOT / "data" / "processed"
    for filename in ["districts.gpkg", "reference.gpkg"]:
        shutil.copyfile(original / filename, folder / filename)
    assert validator.main() == 0
    layer = folder / "districts.gpkg"
    data = gpd.read_file(layer)
    doubled = pd.concat([data, data.iloc[:1]], ignore_index=True)
    doubled.to_file(layer, driver="GPKG")
    assert validator.main() == 1
    message = capsys.readouterr().out
    assert "ОШИБКА  districts" in message
    assert "дубликатов по key: 1" in message
    shutil.copyfile(original / layer.name, layer)
    assert validator.main() == 0
