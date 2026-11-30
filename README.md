# Задание 1. Юнит-тесты для Burger

В рамках задания добавлены юнит-тесты класса `Burger` с использованием `pytest`, параметризации и моков `unittest.mock`.

## Структура проекта

- `praktikum/` — исходные модули приложения;
- `tests/burger_test.py` — тесты класса `Burger`;
- `requirements.txt` — зависимости для запуска тестов.

## Установка зависимостей

```bash
python -m pip install -r requirements.txt
```

## Запуск тестов

```bash
python -m pytest -v
```

## Проверка покрытия класса Burger

```bash
python -m pytest --cov=praktikum.burger --cov-report=term-missing
```

Для создания HTML-отчёта:

```bash
python -m pytest --cov=praktikum.burger --cov-report=html
```
