def get_bread_segment(input_value):

    # Данные о сегментах
    segments = {
        'P1 (Первая цена)': {'range': (0, 50), 'examples': ['Столичный', 'Пшеничный', 'Дарницкий']},
        'P2 (Низкий)': {'range': (50, 90), 'examples': ['Бородинский', 'Цельнозерновой', 'Деревенский']},
        'P3 (Средний)': {'range': (90, 180), 'examples': ['Чиабатта', 'Ржаной', 'Буше']},
        'P4 (Средне-высокий)': {'range': (180, 350), 'examples': ['Пульезе', 'Гречишный', 'Итальянский']},
        'P5 (Премиум)': {'range': (350, float('inf')), 'examples': ['Трюфельный', 'Диетический', 'Мишлен']}
    }

    # Словарь для поиска по названиям
    name_to_segment = {}
    for seg_key, data in segments.items():
        for example in data['examples']:
            name_to_segment[example.lower()] = seg_key

    # Обработка ввода
    if isinstance(input_value, str):
        # Пробуем как число
        try:
            price = float(input_value)
            if price < 0:
                return ("error", "Цена не может быть отрицательной")
            for seg_key, data in segments.items():
                min_p, max_p = data['range']
                if min_p <= price < max_p:
                    return ("result", seg_key)
            return ("result", 'P5')
        except ValueError:
            # Проверяем, содержит ли строка только буквы и пробелы
            if input_value.replace(' ', '').isalpha():
                # Ищем по названию
                name_lower = input_value.lower()
                if name_lower in name_to_segment:
                    return ("result", name_to_segment[name_lower])
                else:
                    return ("error", "Название не найдено")
            else:
                return ("error", "Ввод должен быть числом или текстом")
    else:
        return ("error", "Ввод должен быть числом или текстом")


# Бесконечный цикл
while True:
    print("Введите цену или название (для выхода введите 'q'): ")
    user_input = input().strip()

    if user_input.lower() == 'q':
        print("Выход из программы.")
        break

    if not user_input:
        print("Ошибка: Ввод не может быть пустым")
        print()
        continue

    result_type, message = get_bread_segment(user_input)

    if result_type == "result":
        print("Сегмент: " + message)
    else:
        print("Ошибка: " + message)

    print()