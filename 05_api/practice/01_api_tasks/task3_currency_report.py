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

rates = {
        'USD': 77.2736,
        'EUR': 91.2965,
        'JPY': 0.496107,
        'GBP': 104.4353,
    }


def highest_rate(rates):
    '''Возвращает код валюты с самым высоким курсом.'''
    return max(rates, key=rates.get)



def lowest_rate(rates):
    '''Возвращает код валюты с самым низким курсом.'''
    return min(rates, key=rates.get)


def convert(rates, amount, from_code, to_code):
    '''Переводит amount из валюты from_code в to_code через рубли:
            amount * rates[from_code] / rates[to_code]'''
    try:
        new_rate = round(amount * rates[from_code] / rates[to_code], 2)
    except (KeyError, ZeroDivisionError):
        return None
    return new_rate


def top_expensive(rates, n):
    '''Возвращает список из n кодов самых дорогих валют,
        отсортированных по убыванию курса (самая дорогая первая).'''
    sorted_rates = sorted(rates, key=rates.get, reverse=True)
    return sorted_rates[:n]

print(highest_rate(rates))
print(lowest_rate(rates))
print(top_expensive(rates, 2))