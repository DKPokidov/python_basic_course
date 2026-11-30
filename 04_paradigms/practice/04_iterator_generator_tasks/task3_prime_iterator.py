"""
Задание 3: Итератор простых чисел

Криптограф подбирает простые множители в заданном диапазоне чисел.
Перебирать их все сразу — дорого: простые числа нужны ему по одному,
следующее — только после того, как обработано предыдущее. Эту задачу
решает итератор: объект, который хранит состояние (где мы остановились)
и умеет выдать следующий элемент по требованию.

Создайте класс PrimeIterator(start, end) — итератор, возвращающий все
простые числа в диапазоне [start, end) (end не включается). При каждом
обращении к нему вы должны получить следующее простое число, а когда
числа закончатся — исключение StopIteration. Реализуйте методы __iter__(),
__next__() и __init__(self, start, end).
"""


class PrimeIterator:
    def __init__(self, start, end):
        self.current = start - 1
        self.end = end

    def __iter__(self):
        return self

    def _is_prime(self) -> bool:
        if self.current == 1:
            return False
        for div in range(2, int(self.current**0.5) + 1):
            if self.current % div == 0:
                return False
        else:
            return True

    def __next__(self):
        self.current += 1
        while not self._is_prime():
            self.current += 1
        if self.current >= self.end:
            raise StopIteration
        return self.current


if __name__ == '__main__':
    iterator = PrimeIterator(1, 10)
    for i in iterator:
        print(i)
