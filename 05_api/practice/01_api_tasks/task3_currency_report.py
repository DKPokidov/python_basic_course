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


def highest_rate(rates: dict) -> str:
    return max(rates.items(), key=lambda x: x[1])[0]


def lowest_rate(rates: dict) -> str:
    return min(rates.items(), key=lambda x: x[1])[0]


def convert(rates: dict, amount: int, from_code: str, to_code: str) -> float:
    return amount * rates[from_code] / rates[to_code]


def top_expensive(rates: dict, n: int) -> list:
    return list(map(lambda x: x[0], sorted(rates.items(), reverse=True, key=lambda x: x[1])))[:n]


if __name__ == '__main__':
    from task2_parse_currency import get_all_rates
    from task1_fetch_rates import fetch_rates
    data = fetch_rates()
    rates = get_all_rates(data)
    print(highest_rate(rates))
    print(lowest_rate(rates))
    print(convert(rates, 100, 'USD', 'EUR'))
    print(top_expensive(rates, 5))
