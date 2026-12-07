# module_05_api/practice/01_api_tasks/task4_savings.py
"""
Задание 4. Прикладная задача: планирование путешествия

Вы собираетесь в путешествие и используете курсы ЦБ РФ, чтобы решить,
в какой валюте выгоднее везти бюджет. Все курсы заданы в рублях за единицу
иностранной валюты (VunitRate).

Пример данных rates (словарь {код валюты: курс}):
    rates = {
        'USD': 77.2736,
        'EUR': 91.2965,
        'JPY': 0.496107,
        'GBP': 104.4353,
        'CNY': 11.2394,
    }

Чем ниже курс валюты, тем больше иностранной валюты можно получить
за фиксированную сумму рублей.

Напишите четыре функции:

best_currency_to_travel(rates, budget) -> str
    Возвращает код валюты, в которой за бюджет рублей получится больше всего
    денег (то есть код валюты с наименьшим курсом).

how_much_you_get(rates, budget, code) -> float
    Возвращает, сколько единиц валюты code можно получить за budget рублей:
        budget / rates[code]

currency_trend(rates_today, rates_yesterday, code) -> dict
    Сравнивает курс валюты сегодня и вчера. Возвращает словарь:
        {
            'code': код_валюты,
            'today': курс_сегодня,
            'yesterday': курс_вчера,
            'change': курс_сегодня - курс_вчера,
            'direction': 'up' | 'down' | 'same',
        }
    direction равен 'up', если курс вырос (change > 0), 'down' — если упал
    (change < 0), и 'same' — если не изменился (change == 0.0).

format_rate_table(rates) -> str
    Возвращает многострочную строку с курсами, отсортированными по возрастанию
    курса (самая дешёвая валюта — первая строка). Каждая строка имеет вид:
        'JPY: 0.50 руб.'
    Курс округляется до двух знаков после запятой (f'{курс:.2f}').
    Строки разделяются символом перевода строки '\\n'.
"""


CBR_URL = "https://www.cbr.ru/scripts/XML_daily.asp"

import requests
import xmltodict

def fetch_rates(url=CBR_URL):
    response = requests.get(url, timeout=10)
    try:
        response.raise_for_status()
        data = xmltodict.parse(response.content)
        return data
    except requests.exceptions.HTTPError:
        return None

data = fetch_rates()

def get_currency_rate(data, code):
     for valute in data['ValCurs']['Valute']:
        if valute['CharCode'] == code:
            return float(valute['VunitRate'].replace(',', '.'))


def get_all_rates(data):
    rates = {}
    for valute in data['ValCurs']['Valute']:
        rates[valute['CharCode']] = get_currency_rate(data, valute['CharCode'])
    return rates
    pass

rates = get_all_rates(data)


def best_currency_to_travel(rates, budget):
    rates_tuple_list = [(cur, rates[cur]) for cur in rates.keys()]
    return min(rates_tuple_list, key=lambda x: x[1])[0]


def how_much_you_get(rates, budget, code):
    return budget / rates[code]


def currency_trend(rates_today, rates_yesterday, code):
    output = {
                'code': code,
                'today': rates_today[code],
                'yesterday': rates_yesterday[code],
            }
    output["change"] = output["today"] - output["yesterday"]
    output["direction"] = ["same", ["down", "up"][output['change'] > 0]][bool(output['change'])]
    return output
    # ["same", ...] > 0]][bool(output['change'])] <- условие что не ноль, если ноль(False) то берет нулевой элемент
    # ["down", "up"][output['change'] > 0]
    pass


def format_rate_table(rates):
    rates_tuple_list = [(cur, rates[cur]) for cur in rates.keys()]
    rates_tuple_list.sort(key=lambda x: x[1])
    output_sting = ""
    for code, rate in rates_tuple_list:
        output_sting += f"{code}: {rate:.2f} руб.\n"
    return output_sting
    pass

print(format_rate_table(rates))