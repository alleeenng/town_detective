import game_data as gd
import storage as s
import logic as l
# Цикл для всей игры
def main():
    player = input("Ваше имя:")
    print(f"Добро пожаловать, {player}! Ваша цель: собрать {gd.MIN_CLUES_TO_WIN} улики и обвинить преступника.")
    print("Ночью произошло ограбление в ювелирном магазине.")
    print("Подозреваемые: Петров(petrov), Иванов(ivanov), Кузнецова(kuznetsova), Чернов(chernov).")
    print("Чтобы обвинить преступника, используйте команду accuse <name>.")
    print(f"Всего можно собрать {gd.TOTAL_CLUES} улики. Удачи, детектив!")
        
    print(f"Собрано улик: {len(gd.clues)}")
    print(f"Вы не находитесь ни на какой локации {gd.place}")
    print("Чтобы открыть список команд, введите 'help'")
    
    while True:
        command = input("> ").strip().lower()

        # Справка по командам
        if command == "help":
            gd.show_help()

            # Выход из игры
        elif command == "exit":
            gd.exit_game()
            break

        # Перемещение между локациями
        elif command == "go":
            gd.place = gd.go_to(gd.place)

        # Осмотр текущей локации
        elif command == "look":
            gd.clues, gd.visited = gd.look_around(gd.place, gd.visited, gd.clues)

            # Подбор улики на текущей локации
        elif command == "take":
            gd.clues, gd.visited, gd.taken = gd.take_clue(gd.place, gd.clues, gd.visited, gd.taken)

            # Разговор с подозреваемыми
        elif command.startswith("talk "):
            name = command[5:].strip()    
            gd.talk_to(name, gd.clues)

            # Обвинение подозреваемого
        elif command.startswith("accuse "):
            name = command[7:].strip()     
            is_game_over = gd.accuse(name, gd.CRIMINAL, gd.clues, gd.TOTAL_CLUES) 
            if is_game_over:
                    break  # Выходим из цикла, игра завершена
            # Сохранение данных
        elif command == "save":
            current_data = gd.get_current_state()
            success = s.save_game(current_data)
            if success:
                print("Игра успешно сохранена!")
        # Загрузка данных
        elif command == "load":
            loaded_data = s.load_game()
            if loaded_data is not None:
                gd.place = loaded_data["place"]
                gd.clues = loaded_data["clues"]
                gd.visited = set(loaded_data["visited"])
                gd.taken = set(loaded_data["taken"])
                gd.interviewed = set(loaded_data["interviewed"])
                print("Игра успешно загружена!")
        # Список улик
        elif command == "clues":
            descriptions = l.get_clue_descriptions(gd.clues)
            if not descriptions:
                print("Вы пока не собрали ни одной улики.")
            else:
                print("Ваши улики:")
                for desc in descriptions:
                    print(desc)
        # Статус подозреваемых
        elif command == "suspects":
            statuses = l.get_suspect_status(gd.clues)
            print("Статус подозреваемых:")
            for status in statuses:
                print(status)
        # Неопрошенные свидетели 
        elif command == "witnesses":
            uninterviewed = l.get_uninterviewed_witnesses()
            if not uninterviewed:
                print("Вы уже опросили всех подозреваемых.")
            else:
                print("С кем вы еще не говорили:")
                for name in uninterviewed:
                    print(name)

        else: 
            print("Неизвестная команда. Введите 'help'.")


# Точка входа
if __name__ == "__main__":
    main()