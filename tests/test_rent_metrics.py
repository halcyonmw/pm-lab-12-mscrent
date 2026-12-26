"""Границы публикуемых показателей, пробелы в ответах и единицы измерения."""

import geopandas as gpd
import pandas as pd
import pytest
from shapely.geometry import Point, box

from rent_metrics import condition_counts, segment_prices, spatial_metrics


def offers(prices):
    return pd.DataFrame({"key": ["юг"] * len(prices), "rooms": 1, "price_rub": prices})


def test_limit_and_outlier():
    result = segment_prices(offers([30_000] * 29 + [90_000])).iloc[0]
    assert result.n == 30 and result.enough
    assert result["mean"] == 32_000
    assert result["median"] == 30_000


def test_small_groups_cannot_be_combined_across_rooms():
    data = offers([45_000] * 30)
    data.loc[29, "rooms"] = 2
    result = segment_prices(data)
    assert result.n.tolist() == [29, 1]
    assert result[["mean", "median"]].isna().all().all()


def test_empty_slice():
    assert segment_prices(offers([])).empty


def test_unanswered_is_not_a_ban():
    data = pd.DataFrame({"key": ["x"] * 4, "pets": ["да", "нет", None, "не указано"]})
    row = condition_counts(data, "pets", "pet").loc["x"]
    assert (row.pet_yes, row.pet_no, row.pet_unknown, row.pet_known) == (1, 1, 2, 50)


def test_unknown_category_is_not_a_ban():
    data = pd.DataFrame({"key": ["x"], "children": ["уточнить"]})
    with pytest.raises(ValueError, match="children"):
        condition_counts(data, "children", "child")


def test_distance_and_area_in_kilometres():
    district = gpd.GeoDataFrame({"key": ["x"]}, geometry=[box(0, 0, 1000, 1000)], crs=32637)
    ref = gpd.GeoDataFrame({"qid": ["Q41116"]}, geometry=[Point(800, 900)], crs=32637)
    row = spatial_metrics(district, ref).iloc[0]
    assert row.km2 == pytest.approx(1.0)
    assert row.km == pytest.approx(0.5)
