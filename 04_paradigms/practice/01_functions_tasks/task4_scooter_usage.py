"""
Задание 4: Анализ использования городских электросамокатов

Вы аналитик сервиса кикшеринга. С парка самокатов приходит журнал поездок:
для каждой записи — пользователь, длительность в минутах, дистанция
в километрах и стартовая зона. Компания хочет понимать, с какой скоростью
в среднем ездят клиенты, — особенно в зонах, где установлен лимит скорости.

Напишите функцию analyze_scooter_usage(data):
- Вход: list of dicts {"user_id": int, "duration_min": int,
                       "distance_km": float, "start_zone": str}
- Исходные словари не меняйте: для каждой поездки создайте копию
  с добавленным полем
    speed_kmh = round((distance_km / duration_min) * 60, 1)
  Если duration_min == 0 (поездку «забыли» закрыть приложением) —
  считайте speed_kmh = 0.0.
- Возвращает list of новых dicts с добавленным полем speed_kmh.
"""


def analyze_scooter_usage(data):
    result = []
    for ride in data:
        new_ride = ride.copy()
        if new_ride["duration_min"] == 0:
            new_ride['speed_kmh'] = 0.0
        else:
            new_ride['speed_kmh'] = round((new_ride['distance_km'] / new_ride['duration_min']) * 60, 1)
        result.append(new_ride)
    return result
