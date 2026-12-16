# module_05_api/practice/01_api_tasks/task2_parse_currency.py
"""
Задание 2. Парсинг курсов валют

Вы уже умеете получать данные от API ЦБ РФ и преобразовывать их в словарь.
Теперь напишите функции для извлечения курсов отдельных валют из этого словаря.

Предположим, data — это словарь, полученный из xmltodict.parse, например:

    data = {
        'ValCurs': {
            '@Date': '28.02.2026',
            'Valute': [
                {
                    'CharCode': 'USD',
                    'Nominal': '1',
                    'Name': 'Доллар США',
                    'Value': '77,2736',
                    'VunitRate': '77,2736',
                },
                {
                    'CharCode': 'EUR',
                    'Nominal': '1',
                    'Name': 'Евро',
                    'Value': '91,2965',
                    'VunitRate': '91,2965',
                },
                {
                    'CharCode': 'JPY',
                    'Nominal': '100',
                    'Name': 'Иен',
                    'Value': '49,6107',
                    'VunitRate': '0,496107',
                },
            ]
        }
    }

Обратите внимание: значения курсов хранятся как строки с запятой в качестве
разделителя (например, '77,2736'). Вам нужно преобразовывать их в float,
заменяя запятую на точку: float('77,2736'.replace(',', '.')) -> 77.2736.

У каждой валюты есть поля Value (курс за номинал) и VunitRate (курс за одну
единицу). VunitRate — это «истинный» курс за единицу валюты: для валют с
Nominal=100 они различаются (см. JPY выше). При извлечении курса используйте
VunitRate, если это поле есть в словаре валюты, иначе — Value.

Напишите две функции:

get_currency_rate(data, code) -> float
    Возвращает курс валюты с заданным кодом CharCode как число float.
    Если валюта с таким кодом отсутствует — возвращает None.

get_all_rates(data) -> dict
    Возвращает словарь {код_валюты: курс_float} для всех валют,
    представленных в data.
"""
data = {
            'ValCurs': {
                '@Date': '28.02.2026',
                'Valute': [
                    {
                        'CharCode': 'USD',
                        'Nominal': '1',
                        'Name': 'Доллар США',
                        'Value': '77,2736',
                        'VunitRate': '77,2736',
                    },
                    {
                        'CharCode': 'EUR',
                        'Nominal': '1',
                        'Name': 'Евро',
                        'Value': '91,2965',
                        'VunitRate': '91,2965',
                    },
                    {
                        'CharCode': 'JPY',
                        'Nominal': '100',
                        'Name': 'Иен',
                        'Value': '49,6107',
                        'VunitRate': '0,496107',
                    },
                ]
            }
        }


def get_currency_rate(data, code) -> float:
    index = 0
    while data['ValCurs']['Valute'][index]['CharCode'] != code:
        index += 1
    if data['ValCurs']['Valute'][index]['VunitRate']:
        currency_of_interest = float(data['ValCurs']['Valute'][index]['VunitRate'].replace(',', '.'))
    else:
        currency_of_interest = float(data['ValCurs']['Valute'][index]['Value'].replace(',', '.'))

    return currency_of_interest


def get_all_rates(data) -> dict:
    result = {}
    for items in data['ValCurs']['Valute']:
        result[items['CharCode']] = float(items['VunitRate'].replace(',', '.'))
    return result

print(get_all_rates(data))

print(get_currency_rate(data, 'JPY'))
