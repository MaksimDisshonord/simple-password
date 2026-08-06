import json

# Открываем файл data.json для чтения ("r" = read)
# with автоматически закроет файл после завершения блока
with open("data.json", "r") as file:
# Читаем JSON из файла и превращаем его в Python-словарь
    data = json.load(file)


while True:
    # Получаем данные
    user=input("""
               ====Password Manager====
                
               1. Добавить Сервис/Пароль
               2. Показать все сервисы
               3. Удалить запись
               4. Выход
               
               """)

    if user == "1":
        user_service = input("Введите название сервиса: ")
        user_password = (input("Введите пароль для сервиса: "))
        # Добавляем новую запись в словарь
        # ключ = название сервиса, значение = пароль
        data[user_service] = user_password
    elif user == "2":
        print(data)
        # Вывод всего содержимого словаря
    elif user == "3":
        service_user = input("Введите название записи: ")
        if service_user in data:
            del data[service_user]
            print("Запись Удалена")
        else:
            print("Запись не найдена")

    elif user == "4":
        break
        # Выход





# Открываем файл для записи ("w" = write)
# ВАЖНО: режим "w" перезаписывает файл целиком
with open("data.json", "w") as file:
# Сохраняем Python-словарь в JSON-файл
    json.dump(data, file, indent=4)


