"""Собрать автономную таблицу ставок из опубликованных агрегатов ЛР 2."""

import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "data" / "processed"
TARGET = ROOT / "docs" / "maps" / "rates.html"


def read_table(filename):
    with (TABLES / filename).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def money(value):
    return f"{float(value):,.0f}".replace(",", " ")


def panel(rooms, rows, names):
    ordered = sorted(rows, key=lambda x: (float(x["median"] or "inf"), names[x["key"]]))
    visible = [r for r in ordered if int(r["n"]) >= 30]
    if not visible:
        raise ValueError(f"Нет надёжных групп для {rooms} комнат")
    count = sum(int(r["n"]) for r in ordered)
    low, high = map(money, (visible[0]["median"], visible[-1]["median"]))
    header = f"""
    <section class="p{rooms}" aria-label="Комнатность {rooms}">
    <div class="summary">
      <div><small>Объявлений</small><strong>{money(count)}</strong></div>
      <div><small>Районов с оценкой</small><strong>{len(visible)} из {len(names)}</strong></div>
      <div><small>Медианы, ₽ в месяц</small><strong>{low} – {high}</strong></div>
    </div>
    <table><caption>Районы по возрастанию медианы · ₽ в месяц</caption>
    <thead><tr><th>Район</th><th>Объявл.</th><th>Медиана</th><th>Средняя</th></tr></thead><tbody>"""
    lines = [header]
    for row in ordered:
        n = int(row["n"])
        name = escape(names[row["key"]])
        prefix = f'<tr><th scope="row">{name}</th><td>{n}</td>'
        if n < 30:
            lines.append(prefix + '<td class="few" colspan="2">Малая выборка</td></tr>')
            continue
        width = 100 * float(row["median"]) / 200_000
        bar = f'<i aria-hidden="true" style="width:{width:.2f}%"></i>'
        lines.append(
            prefix + f'<td class="price">{bar}<b>{money(row["median"])}</b></td>'
            f'<td>{money(row["mean"])}</td></tr>'
        )
    lines.append("</tbody></table></section>")
    return "\n".join(lines)


def render():
    names = {row["key"]: row["name"] for row in read_table("district_summary.csv")}
    data = read_table("segments.csv")
    if len(names) != 15 or len(data) != 45:
        raise ValueError("Ожидались 15 районов и 45 сегментов")
    sections = []
    for rooms in (1, 2, 3):
        rows = [r for r in data if int(r["rooms"]) == rooms]
        if len(rows) != len(names) or {r["key"] for r in rows} != set(names):
            raise ValueError("Проверьте соответствие районов и комнатности")
        for r in rows:
            valid = int(r["n"]) >= 30
            if (r["enough"] == "True") != valid:
                raise ValueError("Флаг пригодности не совпал с размером группы")
            if valid != bool(r["median"]) or valid != bool(r["mean"]):
                raise ValueError("Проверьте сокрытие ставок при n < 30")
        sections.append(panel(rooms, rows, names))
    return PAGE.replace("{{panels}}", "\n".join(sections))


PAGE = """<!doctype html>
<html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Аренда квартир в Москве · июнь 2026</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#f4f4ef;color:#143247;font:16px/1.5 system-ui,sans-serif}
main{width:min(920px,94%);margin:38px auto}h1{font-size:clamp(28px,5vw,46px);letter-spacing:-.04em;
line-height:1.13;margin:10px 0 16px}p{max-width:76ch;color:#425c69}
.date{font-size:13px;font-weight:700;color:#14635f;letter-spacing:.11em}
label{display:inline-block;background:white;border:1px solid #ccd9d8;cursor:pointer;
padding:9px 16px;border-radius:22px;font-weight:600;margin:9px 3px 4px 0}
input{position:absolute;opacity:0;width:1px;height:1px}
input:checked+label{background:#123d4c;color:white;border-color:#123d4c}
input:focus-visible+label{outline:3px solid #cc681f;outline-offset:3px}
section{display:none}#r1:checked~.p1,#r2:checked~.p2,#r3:checked~.p3{display:block}
.summary{display:flex;flex-wrap:wrap;gap:14px 44px;margin:20px 0 22px}
strong,small{display:block}small,caption,thead,footer{color:#48616b}
strong{font-size:clamp(20px,3vw,26px);font-variant-numeric:tabular-nums}
table{width:100%;border-spacing:0;border:1px solid #d5deda;border-radius:12px;overflow:hidden;
background:white;font-variant-numeric:tabular-nums}
caption{text-align:left;padding-bottom:8px;font-size:14px}thead{background:#e8eeed;font-size:14px}
th,td{text-align:right;padding:10px 14px;border-bottom:1px solid #e8efeb}
th:first-child{text-align:left}tbody th{font-weight:550}tbody tr:last-child>*{border:0}
.price{position:relative;width:32%}.price b{position:relative;color:#075956}
i{position:absolute;left:0;top:17%;height:66%;background:#c9eee4;border-left:3px solid #158574;
border-radius:0 4px 4px 0}.few{color:#804513}footer{margin:16px 0;font-size:14px}a{color:#145c70}
@media(max-width:610px){th,td{padding:9px 5px}table,thead{font-size:12px}label{padding:8px;
font-size:13px}.summary{gap:10px 22px}th:first-child{overflow-wrap:anywhere}main{margin:19px auto}}
@media print{section{display:block;break-inside:avoid}label{display:none}th,td{padding:4px 7px}}
</style>
<main><div class="date">МОСКВА · ИЮНЬ 2026</div><h1>Сколько стоит снять квартиру</h1>
<p>Выберите число комнат и сравните ставки предложения в 15 районах.
Полоса показывает медиану на общей шкале до 200 000 ₽. Средняя ставка сильнее зависит от дорогих квартир.</p>
<input type="radio" name="rooms" id="r1" checked><label for="r1">1 комната</label>
<input type="radio" name="rooms" id="r2"><label for="r2">2 комнаты</label>
<input type="radio" name="rooms" id="r3"><label for="r3">3 комнаты</label>
{{panels}}
<footer>Для групп меньше 30 объявлений цены скрыты. Суммы округлены до рубля. Площадь 15–120 м².
Районы отобраны по числу однокомнатных квартир. Выводы ограничены июньским срезом.<br>
<a href="https://www.kaggle.com/datasets/beldmian/moscow-rent-cian-with-images/versions/4">
ЦИАН · beldmian / Kaggle v4</a>
 · <a href="https://www.openstreetmap.org/copyright">© участники OpenStreetMap · ODbL</a>
 · <a href="https://www.wikidata.org/wiki/Q41116">Wikidata Q41116</a></footer>
</main></html>"""


if __name__ == "__main__":
    TARGET.write_text(render(), encoding="utf-8", newline="\n")
