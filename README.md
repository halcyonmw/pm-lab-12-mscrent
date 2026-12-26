# Анализ рынка аренды недвижимости в Москве

> Сравниваем ставки аренды квартир в Москве по районам и числу комнат. Отдельно показываем, в каких объявлениях указаны условия проживания с детьми и животными.

**Вариант:** 12 Анализ рынка аренды недвижимости · **Город / регион:** Москва

[![ci](https://github.com/halcyonmw/pm-lab-12-mscrent/actions/workflows/ci.yml/badge.svg)](https://github.com/halcyonmw/pm-lab-12-mscrent/actions/workflows/ci.yml)

## Команда

| Участник | Роли в ЛР 3 | GitHub |
|---|---|---|
| Калиев С. | Менеджер проекта и финансовый аналитик ЛР 3 | @halcyonmw |
| Калиев С. | Владелец продукта и технический лидер ЛР 3 | @wwind01 |

В проекте один участник с двумя учебными аккаунтами. При планировании часы распределены по двум последовательным рабочим окнам.

## ЛР 3. Планирование

[Задачи ЛР 3](https://github.com/users/halcyonmw/projects/1/views/7) · [Roadmap](https://github.com/users/halcyonmw/projects/1/views/5) · [Текущий спринт](https://github.com/users/halcyonmw/projects/1/views/6)

- [Оценки историй и пакетов](docs/estimation.md) и [калькулятор](notebooks/04_plan_calculator.ipynb). В остатке 80 ч, на критическом пути 28 рабочих дней.
- [График и распределение задач](docs/schedule.md) · [бюджет](docs/budget.md) · [коммуникации](docs/communication-plan.md).
- [Устав 1.2](docs/charter.md) и [контрольная точка](docs/meetings/meeting-3-baseline.md). Принято решение Go с условиями. Официальная дата защиты уточняется.
- В [ЛР 4](https://github.com/users/halcyonmw/projects/1/views/8) ведутся две работы из плана Sprint 1, сравнение ставок #48 и проверка слоёв #51.

## ЛР 2. Требования, содержание проекта и данные

[Задачи этапа](https://github.com/users/halcyonmw/projects/1/views/2) · [Общая доска](https://github.com/users/halcyonmw/projects/1/views/1) · [Эпики](https://github.com/users/halcyonmw/projects/1/views/3) · [Бэклог](https://github.com/users/halcyonmw/projects/1/views/4)

| Работа | Задачи | Результат |
|---|---|---|
| Замечания по ЛР 1 и переход к ЛР 2 | [#27](https://github.com/halcyonmw/pm-lab-12-mscrent/issues/27), #28 | [Журнал ИИ](docs/ai-usage.md#8-журнал), роли и статус в [PR #57](https://github.com/halcyonmw/pm-lab-12-mscrent/pull/57) |
| Содержание и план работ | #29–33, #39 | [Требования и MVP](docs/requirements.md), [WBS](docs/wbs.md), [устав 1.1](docs/charter.md) и [риски](docs/risk-register.md) в [PR #57](https://github.com/halcyonmw/pm-lab-12-mscrent/pull/57) |
| Данные и анализ | #34–38 | [Критерии готовности](docs/definition-of-done.md), [профиль](docs/data-quality.md), [карта](docs/img/rent.png) и [HTML для скачивания](docs/maps/rent.html) в [PR #56](https://github.com/halcyonmw/pm-lab-12-mscrent/pull/56) |
| Обзор и выпуск | [#40](https://github.com/halcyonmw/pm-lab-12-mscrent/issues/40) | [Протокол обзора](docs/meetings/meeting-2-review.md) и [релиз v0.2-scope](https://github.com/halcyonmw/pm-lab-12-mscrent/releases/tag/v0.2-scope) |

Эпики #41–46 и истории #47–51 переходят в планирование ЛР 3. Из вопросов по данным за пределами MVP остаётся [поиск второго среза для годового сравнения](https://github.com/halcyonmw/pm-lab-12-mscrent/issues/55).

## ЛР 4. Риски, качество и Sprint 1

[Задачи ЛР 4](https://github.com/users/halcyonmw/projects/1/views/8) · [Sprint 1](https://github.com/users/halcyonmw/projects/1/views/6) · [Сравнение ставок](https://github.com/halcyonmw/pm-lab-12-mscrent/blob/9429499/docs/rates.md)

| Участник | Роли в ЛР 4 | Зона ответственности |
|---|---|---|
| @halcyonmw | Менеджер, владелец продукта | Прогноз срока, реестр, проверка цен и выпуск |
| @wwind01 | Технический лидер, ответственный за качество | Геослои, тесты, правила и условия передачи данных |

- [Реестр рисков](docs/risk-register.md) · [Моделирование](notebooks/05_risk_monte_carlo.ipynb) · [График](docs/img/monte_carlo.png).
- [План качества](docs/quality-plan.md) · [Правила main](docs/adr/ADR-002-release-controls.md) · [Проверка CI](https://github.com/halcyonmw/pm-lab-12-mscrent/issues/77).
- [Итоги обзора](docs/meetings/meeting-4-review.md) · [ретроспектива](docs/meetings/meeting-4-retro.md) · [статус-отчёт №1](https://github.com/halcyonmw/pm-lab-12-mscrent/issues/96).

## Источники данных

- [ЦИАН через beldmian / Kaggle v4](https://www.kaggle.com/datasets/beldmian/moscow-rent-cian-with-images/versions/4) · июнь 2026 года. В карточке архива указана CC0. В результатах нет текстов объявлений, контактов и фотографий.
- [© участники OpenStreetMap](https://www.openstreetmap.org/copyright) · границы и производная пространственная база по [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
- [Wikidata Q41116](https://www.wikidata.org/wiki/Q41116) · координаты Красной площади, CC0.

[Поставщики и версии](data/sources.md) · [Файлы и условия повторного использования](data/README.md) · [Условия использования кода](LICENSE)

## Ссылки

- Устав проекта: [docs/charter.md](docs/charter.md)
- Риски и качество: [реестр рисков](docs/risk-register.md), [план качества](docs/quality-plan.md), [правила работы с репозиторием](CONTRIBUTING.md)
- План проекта: [оценки](docs/estimation.md), [календарный план](docs/schedule.md), [бюджет](docs/budget.md), [коммуникации](docs/communication-plan.md)
- Как сделать Pull Request в браузере: [docs/guides/pr-web-ui.md](docs/guides/pr-web-ui.md)
- Данные и реестр источников: [data/README.md](data/README.md), [data/sources.md](data/sources.md)
- Ноутбуки (запуск в Google Colab): [notebooks/README.md](notebooks/README.md)
- Журнал использования ИИ: [docs/ai-usage.md](docs/ai-usage.md)

## Лабораторные работы

Все работы — этапы одного проекта: результат каждой становится входом следующей. В начале каждой работы запустите **Actions → Bootstrap** с её номером: появятся этап (milestone), метки и стартовые задачи.

| ЛР | Тема | Главные результаты | Релиз | Задание | Статус |
|---|---|---|---|---|---|
| 1 | Инициация проекта | Командный договор, бизнес-обоснование, устав, стейкхолдеры и RACI, реестр рисков, доска задач | [`v0.1-initiation`](https://github.com/halcyonmw/pm-lab-12-mscrent/releases/tag/v0.1-initiation) | [lab-1](docs/tasks/lab-1-assignment.md) | принята |
| 2 | Требования, содержание проекта и данные | Бэклог с эпиками и историями, WBS, DoR и DoD, реестр источников, отчёт о качестве данных, первые карты | [`v0.2-scope`](https://github.com/halcyonmw/pm-lab-12-mscrent/releases/tag/v0.2-scope) | [lab-2](docs/tasks/lab-2-assignment.md) | сдана |
| 3 | Планирование: оценка, календарный план, ресурсы и бюджет | Оценки, критический путь, календарный план с буфером, ресурсы, релизный план, бюджет и окупаемость, план коммуникаций, план Sprint 1 | [`v0.3-plan`](https://github.com/halcyonmw/pm-lab-12-mscrent/releases/tag/v0.3-plan) | [lab-3](docs/tasks/lab-3-assignment.md) | сдана |
| 4 | Риски, качество и организация разработки | Реестр рисков с Монте-Карло и деревом решений, правовые риски, план качества, правила ветки `main`, CI, выполненный Sprint 1, статус-отчёт | [`v0.4`](https://github.com/halcyonmw/pm-lab-12-mscrent/releases/tag/v0.4) | [lab-4](docs/tasks/lab-4-assignment.md) | сдана |
| 5 | Исполнение, мониторинг и управление изменениями | Sprint 2–3, метрики хода проекта, запросы на изменение | `v0.5`, `v0.6-mvp` | появится позже | не начата |
| 6 | Завершение, релиз и защита | Финальный релиз, итоговый отчёт, ретроспектива проекта, защита | `v1.0` | появится позже | не начата |

В столбце «Статус» отмечайте: не начата, в работе, сдана, принята.

---

## Как начать работу (для студентов)

1. **Создайте свой репозиторий из шаблона.** На странице шаблона нажмите **Use this template → Create a new repository**. Название: `pm-lab-<номер варианта>-<название проекта>`, например `pm-lab-00-aquamap`. Видимость: **Public**. На бесплатном тарифе GitHub защита ветки `main` работает только в публичных репозиториях. Поэтому не храните здесь пароли, ключи доступа и персональные данные.
2. **Добавьте участников.** Settings → Collaborators → Add people. Добавьте всех членов группы и преподавателя.
3. **Подготовьте трекер одним нажатием.** Откройте вкладку **Actions → Bootstrap: метки, этап и стартовые задачи → Run workflow**, выберите номер лабораторной работы (**1**) и нажмите **Run workflow**. Через минуту в репозитории появятся метки, этап «ЛР1: Инициация» и 13 стартовых задач. Назначьте на них исполнителей. В начале каждой следующей работы запускайте workflow снова с её номером.
   - Если вкладка Actions просит включить workflows, нажмите кнопку включения.
4. **Создайте доску.** Вкладка **Projects → New project → Board**. Колонки: `Backlog`, `To Do`, `In Progress`, `In Review`, `Done`. Добавьте в проект созданные задачи (в самой доске: Add item). Ссылку на доску вставьте в этот README.
5. **Заполните README.** Название, участники, роли, вариант.
6. **Работайте по заданию** текущей лабораторной из таблицы выше, начиная с [ЛР 1](docs/tasks/lab-1-assignment.md).
7. **Подтягивайте файлы новых работ из шаблона.** Команды приведены в шаге 0 каждого задания, начиная с ЛР 2.

## Правила работы

Подробно — в [CONTRIBUTING.md](CONTRIBUTING.md) (с ЛР 4).

- Нет задачи в трекере, нет работы.
- Каждое изменение попадает в `main` через Pull Request. В описании PR пишите `Closes #N`, у PR должна быть метка.
- Ветку создавайте из задачи и называйте `<тип>/<номер>-<кратко>`, например `feat/42-schools-300m`.
- Каждый участник должен быть и автором PR, и ревьюером. ИИ не может быть ревьюером.
- С ЛР 4 PR вливается, только когда автопроверка `ci / quality` зелёная и есть одобрение ревьюера. Ноутбуки сохраняйте без вывода ячеек.
- Если вы использовали ИИ-ассистента, запишите это в [docs/ai-usage.md](docs/ai-usage.md): сервис, модель, промпт, токены, как проверили ответ. Подробная инструкция и пример заполнения — в самом файле.
- Сообщения коммитов: `тип: описание (#N)`, например `docs: add stakeholder register (#5)`.
- Данные OpenStreetMap распространяются по лицензии ODbL: на картах и в отчётах указывайте «© участники OpenStreetMap» со ссылкой на <https://www.openstreetmap.org/copyright>.

## Структура репозитория

```
├── README.md
├── docs/
│   ├── team-agreement.md        командный договор
│   ├── business-case.md         проблема, ценность, альтернативы
│   ├── charter.md               устав проекта
│   ├── stakeholders.md          стейкхолдеры, матрица, RACI
│   ├── adr/                     записи о принятых решениях
│   ├── meetings/                протоколы и интервью
│   ├── ai-usage.md              журнал использования ИИ с инструкцией
│   ├── ai-logs/                 экспорт переписки с ИИ (по желанию)
│   ├── requirements.md          требования (ЛР 2)
│   ├── wbs.md                   иерархическая структура работ (ЛР 2)
│   ├── definition-of-done.md    DoR и DoD (ЛР 2)
│   ├── data-quality.md          отчёт о качестве данных (ЛР 2)
│   ├── estimation.md            оценки трудоёмкости (ЛР 3)
│   ├── schedule.md              сетевой график, Гант, ресурсы, спринты (ЛР 3)
│   ├── budget.md                бюджет, TCO и окупаемость (ЛР 3)
│   ├── communication-plan.md    план коммуникаций (ЛР 3)
│   ├── risk-register.md         реестр рисков, Монте-Карло, правовые риски (ЛР 4)
│   ├── quality-plan.md          план управления качеством (ЛР 4)
│   ├── img/, maps/              карты: статичные и интерактивные
│   ├── guides/                  инструкции (Pull Request в браузере)
│   └── tasks/                   тексты заданий лабораторных работ (ЛР 1–4)
├── data/
│   ├── README.md                как получить данные
│   ├── sources.md               реестр источников данных
│   ├── raw/                     сырые данные (не хранятся в Git)
│   ├── manual/                  таблицы, собранные вручную
│   ├── processed/               очищенные слои
│   └── validation.json          правила проверки слоёв (ЛР 4)
├── notebooks/                   сбор, профилирование и анализ данных, калькулятор плана, Монте-Карло
├── src/                         расчётные функции, проверяемые тестами (ЛР 4)
├── tests/                       автотесты pytest (ЛР 4)
├── scripts/validate_data.py     проверка слоёв по data/validation.json (ЛР 4)
├── CONTRIBUTING.md              правила работы с репозиторием (ЛР 4)
├── requirements.txt             зависимости Python для ноутбуков
├── requirements-dev.txt         инструменты проверки качества (ЛР 4)
├── pyproject.toml               настройки ruff и pytest (ЛР 4)
└── .github/
    ├── ISSUE_TEMPLATE/          шаблоны задач: задача, история, эпик, риск, проблема данных, ошибка
    ├── pull_request_template.md шаблон Pull Request
    ├── release.yml              категории автоматических заметок к релизу (ЛР 4)
    ├── scripts/bootstrap.sh     создание меток, этапов и стартовых задач
    └── workflows/               bootstrap, ci (автопроверка качества), lab1-check … lab4-check
```
