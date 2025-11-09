import json
import os

DATA_FILE = "data/messages.json"

def save_message(message):
    # Если файла нет — создаём с пустым списком
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)

    # Читаем файл, если пустой — создаём пустой список
    with open(DATA_FILE, "r+", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            data = []

        data.append(message)
        f.seek(0)
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.truncate()  # удаляем остатки старого файла, если длина изменилась
