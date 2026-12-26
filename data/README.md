# Как повторить расчёт по Москве

Контрольная версия — [ЦИАН на Kaggle v4, районы OSM и точка Wikidata](sources.md). Для работы хватит CSV, фотографии не требуются. Копии исходной таблицы содержат тексты объявлений. Храните их локально или в закрытой папке команды.

## Запуск с нуля

1. Из корня рабочей копии с Python 3.11+ создайте среду и запустите Jupyter. Пример для PowerShell приведён ниже.
2. Убедитесь, что в `data/manual/red_square.csv` одна строка Q41116. Файл `population_by_district.csv` относится к примеру из шаблона и не используется.
3. Откройте [01](../notebooks/01_data_collection.ipynb) и выполните все ячейки. В `raw/` появятся `listings.csv`, `admin.geojson` и `_download_log.json`. Ноутбук сверит SHA-256 обеих загрузок. Если Kaggle требует входа, скачайте только `moscow_rent_all.csv` из версии 4, при необходимости распакуйте и сохраните как `data/raw/listings.csv` без пересохранения в Excel.
4. Выполните [02](../notebooks/02_data_profiling.ipynb) сверху вниз. Ожидается 4 047 строк, 15 районов и одна точка. Затем выполните [03](../notebooks/03_spatial_analysis.ipynb). Контроль — 39 пригодных сегментов из 45, 1 828 однокомнатных квартир.
5. Проверьте слои командой `.venv\Scripts\python.exe scripts/validate_data.py`. Перед коммитом очистите вывод ячеек. Сырые данные исключены из Git.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m jupyter lab
```

В Google Colab создайте в «Мой диск» каталог `pm-lab-12-mscrent/data/manual` и скопируйте туда `red_square.csv`. Откройте те же ноутбуки по очереди, подтвердите подключение своего Диска. При другом названии измените `PROJECT_FOLDER` во всех трёх. Результаты окажутся в одноимённых подпапках на Диске. Проверьте версию GeoPandas ≥1.0 перед запуском. В проекте проверен локальный запуск.

## Выходные файлы

| Файл в processed | Одна строка или объект | Размер выборки |
|---|---|---:|
| [rent.csv](processed/rent.csv) | Предложение без адреса, контактов и ID. Два независимых признака условий | 4 047 |
| [districts.gpkg](processed/districts.gpkg) | Район по ключу `key`, EPSG:4326 | 15 |
| [reference.gpkg](processed/reference.gpkg) | Красная площадь, EPSG:4326 | 1 |
| [segments.csv](processed/segments.csv) | Район × число комнат. При n < 30 цены скрыты | 45 |
| [district_summary.csv](processed/district_summary.csv) | Район и его однокомнатные предложения. Ставки в руб./мес., плотность на км², расстояния в км, известность условий в % | 15 |

[Картограмма](../docs/img/rent.png) и [интерактивная карта](../docs/maps/rent.html) создаются в 03. Скачайте HTML и откройте локально. Он работает без сети. Ссылки на источники требуют интернета.

Суммы CSV при повторном локальном запуске с чистой папкой совпали. Проверены Python 3.13, GeoPandas 1.2.1, pandas 3.1.2, Shapely 2.2.0 и Matplotlib 3.11.2. Двоичные файлы GeoPackage могут различаться временем записи. Для них сравнивайте геометрию, ключи и CRS.

Границы и производная пространственная база — [© участники OpenStreetMap](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Другие источники и ограничения описаны в [реестре](sources.md).

## Передача результатов

| Файлы в processed | Основание и способ передачи |
|---|---|
| rent.csv | Обезличенные фактические поля из DS-01. В карточке версии v4 указана CC0. Не публикуем исходные карточки, фотографии, персональные сведения и ссылки |
| reference.gpkg | Координаты DS-03, [Wikidata CC0](https://www.wikidata.org/wiki/Wikidata:Licensing) |
| districts.gpkg, district_summary.csv и segments.csv | Для пространственной базы и агрегатов, отобранных по связанным границам, сохраняем [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) и авторство [участников OpenStreetMap](https://www.openstreetmap.org/copyright) |

Вместе с картами передаём ссылку на [производную базу](processed/) и [описание источников](sources.md). Преобразования доступны в [02](../notebooks/02_data_profiling.ipynb) и [03](../notebooks/03_spatial_analysis.ipynb). Для Colab скопируйте также папку src в корень проекта рядом с data и notebooks. Веб-карта работает из файла. Права на изображения и тексты поставщика не передаются. Перед публикацией других полей нужно решить [вопрос #92](https://github.com/halcyonmw/pm-lab-12-mscrent/issues/92).
