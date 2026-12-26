"""Показатели июньского среза. Денежная единица — рубль за месяц."""

import pandas as pd

MIN_OBSERVATIONS = 30


def segment_prices(listings: pd.DataFrame) -> pd.DataFrame:
    """Рассчитать ставки, сохранив численность малых групп без публикации их цен."""
    cols = ["key", "rooms", "price_rub"]
    if listings[cols].isna().any().any():
        raise ValueError("Для расчёта нужны район, комнатность и ставка")
    if not listings["price_rub"].between(15_000, 200_000).all():
        raise ValueError("Ставка вне границ июньской выборки")
    if not listings["rooms"].isin([1, 2, 3]).all():
        raise ValueError("Допустимы квартиры с одной, двумя или тремя комнатами")
    out = (
        listings.groupby(["key", "rooms"], observed=True)["price_rub"]
        .agg(n="size", mean="mean", median="median")
        .reset_index()
    )
    out["enough"] = out["n"].ge(MIN_OBSERVATIONS)
    out.loc[~out["enough"], ["mean", "median"]] = float("nan")
    return out


def condition_counts(listings: pd.DataFrame, column: str, prefix: str) -> pd.DataFrame:
    """Ответы о детях и животных учитываются независимо, пустое поле не равно запрету."""
    answers = listings[column].fillna("не указано")
    codes = {"да": "yes", "нет": "no", "не указано": "unknown"}
    if not answers.isin(codes).all() or listings["key"].isna().any():
        raise ValueError(f"Проверьте район и категории в {column}")
    counts = pd.DataFrame({
        prefix + "_" + suffix: answers.eq(answer).groupby(listings["key"]).sum()
        for answer, suffix in codes.items()
    })
    total = counts.sum(axis=1)
    counts[prefix + "_known"] = (1 - counts[prefix + "_unknown"] / total) * 100
    return counts


def spatial_metrics(districts, reference):
    """Площадь полигона в км² и расстояние от внутренней точки до ориентира в км."""
    if len(reference) != 1 or reference.iloc[0]["qid"] != "Q41116":
        raise ValueError("Ожидается одна точка Красной площади Q41116")
    if districts.empty or not districts["key"].is_unique or districts["key"].isna().any():
        raise ValueError("Нужны районы с уникальными ключами")
    metric = districts.to_crs("EPSG:32637")
    point = reference.to_crs(metric.crs).geometry.iloc[0]
    areas = districts.copy()
    areas["km2"] = metric.area / 1_000_000
    areas["km"] = metric.representative_point().distance(point) / 1000
    if not areas["km2"].gt(0).all() or not areas["km"].ge(0).all():
        raise ValueError("Проверьте площадь районов и координаты ориентира")
    return areas
