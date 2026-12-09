# Завдання 1
# Напишіть гру «Wordy». Є загадане комп’ютером
# слово з 5-ти літер, здача користувача вгадати його.
# Користувач по черзі вводить свої варіанти відповіді
# після чого показується статистика:
# ● скільки літер правильні і стоять в правильному
# місці
# ● скільки літер правильні, але стоять в
# неправильному місці
# Гра продовжується поки користувач не вгадає слово,
# або не введе END(в цьому випадку показати загадане
# слово. Приклад вибору випадкового слова

import random

# список з варіантами слів
words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

# вибір випадково слова зі списку (скопіювала)
secret_word = random.choice(words)

# Код гри
while True:
    user_word = input("Введіть слово (5 літер): ").lower()

    # Перевіряємо чи користувач хоче вийти, виграв чи не то ввів
    if user_word == "end":
        print(secret_word)
        break
    elif user_word == secret_word:
        print("Перемога!")
        break
    elif len(user_word) != 5:
        print("Слово має складатися з 5 літер!")
        continue

    # Змінні робимо в середені циклу, бо вони актуальні тількі 1 ітерацію
    correct_place = 0
    correct_letter = 0
    temp_user_letter = []
    temp_secret_letter = []

    # Спочатку рахуємо скількі повних совпадінь, а несівпадіння записуємо в окремі списки
    for i in range(len(secret_word)):
        if secret_word[i] == user_word[i]:
            correct_place += 1
        else:
            temp_user_letter.append(user_word[i])
            temp_secret_letter.append(secret_word[i])

    # Перевіряємо літери що залишилися окремо, щоб виключити ті, що порахувалися вище
    for i in range(len(temp_user_letter)):
        letter = temp_user_letter[i]
        if temp_user_letter[i] in temp_secret_letter:
            correct_letter += 1
            temp_secret_letter.remove(letter)

    # Показуємо статистику
    print("Літери правильні і стоять в правильному місці - ", correct_place)
    print("Літери правильні, але стоять в неправильному місці", correct_letter)
