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


def _iter_valutes(data):
    """Возвращает список валют; xmltodict отдаёт словарь, если валюта одна."""
    valutes = data["ValCurs"]["Valute"]
    if isinstance(valutes, dict):
        return [valutes]
    return valutes


def _to_float(value):
    """Преобразует строку курса с запятой: '77,2736' -> 77.2736."""
    return float(value.replace(",", "."))


def get_currency_rate(data, code):
    for valute in _iter_valutes(data):
        if valute.get("CharCode") == code:
            value = valute.get("VunitRate") or valute.get("Value")
            return _to_float(value)
    return None


def get_all_rates(data):
    rates = {}
    for valute in _iter_valutes(data):
        code = valute.get("CharCode")
        value = valute.get("VunitRate") or valute.get("Value")
        if code is None or value is None:
            continue
        rates[code] = _to_float(value)
    return rates
