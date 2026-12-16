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

rates = {
        'USD': 77.2736,
        'EUR': 91.2965,
        'JPY': 0.496107,
        'GBP': 104.4353,
        'CNY': 11.2394,
    }


def best_currency_to_travel(rates, budget):
    '''Возвращает код валюты, в которой за бюджет рублей получится больше всего
        денег (то есть код валюты с наименьшим курсом).'''
    best_travel_valute = min(rates, key=rates.get)
    valute_budget = round(budget / valute_budget, 2)
    return valute_budget


def how_much_you_get(rates, budget, code):
    '''Возвращает, сколько единиц валюты code можно получить за budget рублей:
            budget / rates[code]'''
    return round(budget / rates[code], 2)


def currency_trend(rates_today, rates_yesterday, code):
    '''Сравнивает курс валюты сегодня и вчера. Возвращает словарь:
            {
                'code': код_валюты,
                'today': курс_сегодня,
                'yesterday': курс_вчера,
                'change': курс_сегодня - курс_вчера,
                'direction': 'up' | 'down' | 'same',
            }   
        direction равен 'up', если курс вырос (change > 0), 'down' — если упал
        (change < 0), и 'same' — если не изменился (change == 0.0).'''
    result = {}
    result['code'] = code
    result['today'] = rates_today[code]
    result['yesterday'] = rates_yesterday[code]
    result['change'] = round(rates_today[code] - rates_yesterday[code], 2)
    if result['change'] > 0:
        result['direction'] = 'up'
    elif result['change'] < 0:
        result['direction'] = 'down'
    else:
        result['direction'] = 'same'
    return result

def format_rate_table(rates):
    '''Возвращает многострочную строку с курсами, отсортированными по возрастанию
        курса (самая дешёвая валюта — первая строка). Каждая строка имеет вид:
            'JPY: 0.50 руб.'
        Курс округляется до двух знаков после запятой (f'{курс:.2f}').
        Строки разделяются символом перевода строки '\\n'.'''
    lines = []
    sorted_rates = sorted(rates, key=rates.get)
    for code in sorted_rates:
        result_str = f'{code}: {rates[code]:.2f} руб.'
        lines.append(result_str)
    return '\n'.join(lines)


print(format_rate_table(rates))
