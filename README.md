
# Учёт амортизации основных средств

[![Tests](https://github.com/DaniilMech/amortization-gui/actions/workflows/tests.yml/badge.svg)](https://github.com/DaniilMech/amortization-gui/actions/workflows/tests.yml)

Настольное приложение (PyQt5) для расчёта амортизации основных средств.

## Возможности

- Расчёт амортизации по типам основных средств.
- Сохранение записей в базу данных SQLite (`harvest.db`).
- Построение диаграммы «факт — план».
- Автоматические тесты (pytest) и CI через GitHub Actions.

## Установка и запуск

```bash
pip install -r requirements.txt
python main.py
```

## Пример расчёта

- Тип: комбайн
- Год: 2024
- Стоимость: 500
- Дата ввода: 01.01.2020

Результат: остаточный срок 20.0 лет, амортизация 20.00.

## Скриншоты

![Вкладка ввода данных](docs/input_tab.png)

![Вкладка диаграммы](docs/chart_tab.png)

## Тесты

```bash
python -m pytest tests/ -v
```

## Разработчик

Мечетнов Даниил