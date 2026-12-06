"""
Задание 5: Работа с файлами

Системный администратор городского архива хочет автоматизировать обычную
процедуру: файл-источник перенести в архивную зону под новым именем,
а оригинал удалить, чтобы на диске не плодились дубликаты. Раньше это
делали вручную — теперь поручают скрипту.

Напишите скрипт, который в текущей директории:

1. Создаёт файл original.txt и записывает в него строку «Это оригинальный файл.».
2. Копирует original.txt в copy.txt.
3. Переименовывает copy.txt в renamed_copy.txt.
4. Удаляет original.txt.

В конце работы должен существовать только файл renamed_copy.txt
с сохранённым содержимым, а файлы original.txt и copy.txt не должны
существовать.
"""
from pathlib import Path
original = Path("original.txt")
original.write_text("Это оригинальный файл.", encoding="utf-8")

copy = Path("copy.txt")
copy.write_text(original.read_text(encoding="utf-8"), encoding="utf-8")

renamed = Path("renamed_copy.txt")
copy.rename(renamed)

original.unlink()

print("Готово. В директории остался файл:", renamed)
