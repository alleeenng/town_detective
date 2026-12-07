import json

def save_game(state, filename="detective_save.json"):
    try:
        with open(filename, 'w', encoding="utf-8") as file:
            json.dump(state, file, ensure_ascii=False, indent=4)
        return True
    except Exception as e:
        return False

def load_game(filename="detective_save.json"):
    try:
        with open(filename, 'r', encoding="utf-8") as file:
            state = json.load(file)
            return state
    except FileNotFoundError:
        print("Файл сохранения не найден. Начинаем новую игру.")
        return None
    except json.JSONDecodeError:
        print("Ошибка: файл сохранения поврежден (некорректный JSON).")
        return None