# module_05_api/practice/01_api_tasks/task3_currency_report.py
"""
Задание 3. Отчёт и конвертация валют

Продолжаем работать с курсами валют. Пусть rates — это словарь вида
{CharCode: курс_float}, который вы получаете функцией get_all_rates из
задания 2.

    rates = {
        'USD': 77.2736,
        'EUR': 91.2965,
        'JPY': 0.496107,
        'GBP': 104.4353,
    }

Напишите функции для анализа и конвертации.

highest_rate(rates) -> str
    Возвращает код валюты с самым высоким курсом.

lowest_rate(rates) -> str
    Возвращает код валюты с самым низким курсом.

convert(rates, amount, from_code, to_code) -> float
    Переводит amount из валюты from_code в to_code через рубли:
        amount * rates[from_code] / rates[to_code]

top_expensive(rates, n) -> list
    Возвращает список из n кодов самых дорогих валют,
    отсортированных по убыванию курса (самая дорогая первая).
"""


def highest_rate(rates):
    if not rates:
        return None
    return max(rates, key=rates.get)


def lowest_rate(rates):
    if not rates:
        return None
    return min(rates, key=rates.get)


def convert(rates, amount, from_code, to_code):
    return amount * rates[from_code] / rates[to_code]


def top_expensive(rates, n):
    sorted_codes = sorted(rates, key=rates.get, reverse=True)
    return sorted_codes[:n]
