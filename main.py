import json

# Открываем файл data.json для чтения ("r" = read)
# with автоматически закроет файл после завершения блока
with open("data.json", "r") as file:
    # Читаем JSON из файла и превращаем его в Python-словарь
    data = json.load(file)

# Получаем данные
user_service = input("Введите название сервиса: ")
user_password = (input("Введите пароль для сервиса: "))
# Добавляем новую запись в словарь
# ключ = название сервиса, значение = пароль
data[user_service] = user_password

# Открываем файл для записи ("w" = write)
# ВАЖНО: режим "w" перезаписывает файл целиком
with open("data.json", "w") as file:
    # Сохраняем Python-словарь в JSON-файл
    json.dump(data, file, indent=4)


