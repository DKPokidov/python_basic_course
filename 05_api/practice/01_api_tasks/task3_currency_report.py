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

# CBR_URL = "https://www.cbr.ru/scripts/XML_daily.asp"

# import requests
# import xmltodict

# def fetch_rates(url=CBR_URL):
#     response = requests.get(url, timeout=10)
#     try:
#         response.raise_for_status()
#         data = xmltodict.parse(response.content)
#         return data
#     except requests.exceptions.HTTPError:
#         return None

# data = fetch_rates()
# print(data)

# def get_currency_rate(data, code):
#      for valute in data['ValCurs']['Valute']:
#         if valute['CharCode'] == code:
#             return float(valute['VunitRate'].replace(',', '.'))


# def get_all_rates(data):
#     rates = {}
#     for valute in data['ValCurs']['Valute']:
#         rates[valute['CharCode']] = get_currency_rate(data, valute['CharCode'])
#     return rates
#     pass

# rates = get_all_rates(data)


def highest_rate(rates):
    rates_tuple_list = [(cur, rates[cur]) for cur in rates.keys()]
    return max(rates_tuple_list, key=lambda x: x[1])[0]
    pass

# print(highest_rate(rates))

def lowest_rate(rates):
    rates_tuple_list = [(cur, rates[cur]) for cur in rates.keys()]
    return min(rates_tuple_list, key=lambda x: x[1])[0]
    pass


def convert(rates, amount, from_code, to_code):
    return amount * rates[from_code] / rates[to_code]
    pass


def top_expensive(rates, n):
    rates_tuple_list = [(cur, rates[cur]) for cur in rates.keys()]
    rates_tuple_list.sort(key=lambda x: x[1])
    return [cur[0] for cur in rates_tuple_list[::-1][:n]]
    pass

# print(top_expensive(rates, 4))