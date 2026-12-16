# Завдання 1
# Напишіть функцію яка виводить на екран елементи
# списку, кожен на окремому рядку та з невеликим
# відступом(4 пробіли). Перед елементами списку треба ще
# вивести певну фразу
# Якщо список порожній, то просто вивести фразу:
# Список порожній
# Параметри:
# ● list – сам список
# ● str – фраза на початку

# def show_list(items:list, heading:str) -> None:
#     if len(items) == 0:
#         print("Список порожній")
#     else:
#         print(heading)
#         for item in items:
#             print("   ",item)
#
# # приклад використання
# products = ["Молоко", "Хліб", "Яйця", "Сир"]
# show_list(products, "Вміст кошика")

# Завдання 2
# Напишіть функцію, яка повертає список тих імен, які
# починаються на певну літеру
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
# Результат: list – список імен, які починаються на
# потрібну літеру
# Виправіть помилку в коді

# Виправленний код
# def find_names(names, letter):
#     correct_names = []
#
#     for name in names:
#         if name[0].upper() == letter.upper():
#             correct_names.append(name)
#
#     return correct_names
#
#
# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names(names,"а")
#
# print(filtered_names)

# Завдання 3
# Напишіть функцію яка видаляє певний елемент зі
# списку.
# Параметри:
# ● list – список елементів
# ● str – елемент для видалення
# Функція нічого не повертає, список повинен
# змінитися за межами функці

# def rem_item (user_list: list, removed_item: str) -> None:
#     if removed_item in user_list:
#         user_list.remove(removed_item)
#
# products = ["Молоко", "Хліб", "Яйця", "Сир"]
# print(products)
# rem_item(products, "Хліб")
# print(products)

# Завдання 4
# Напишіть програму для плейлисту
# Функціонал:
# 1. показати плейлист
# 2. додати пісню(в кінець списку)
# 3. видалити пісню за назвою
# 4. знайти пісню за частиною назви
# 5. перемішати плейлист
# 6. вихід
# Для кожного пункту(окрім виходу) напишіть
# відповідну функцію.
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● показати плейлист(фактично вже написана в
# завданні 1)
# ● отримати назву пісні від користувача,
# Додаткові вимоги
# ● регістр назви пісні немає значення, можете
# зберігати все малими літерами
# ● якщо треба показати порожній плейлист, то
# виведіть повідомлення що плейлист порожній
# ● якщо користувач хоче додати пісню яка вже є в
# плейлисту, то не додавати а вивести відповідне
# повідомлення
# ● якщо користувач хоче видалити пісню якої
# немає в плейлисту, то вивести повідомлення
# про це
# Скористайтесь шаблоном

# 4 і 5 завдання зробила одразу щоб не дублювати
import random


# Функція для меню
def show_options():
    print("1. показати плейлист")
    print("2. додати пісню(в кінець списку)")
    print("3. видалити пісню за назвою")
    print("4. знайти пісню за частиною назви")
    print("5. перемішати плейлист")
    print("6. вихід")
    print("7. показати відсортований плейлист")


# Відображення плейлиста з перевіркою на порожність
def show_playlist(playlist):
    if playlist == []:
        print("Плейлист порожній")
    else:
        for i in range(len(playlist)):
            print(i + 1, " - ", playlist[i])


# Функція для вводу пісні
def get_song():
    song = input("Введіть назву пісні: ").strip().lower()
    return song


# Додання + перевірка чи є пісня вже в плейлисті
def add_song(playlist, song):
    if song in playlist:
        print("Пісня вже є в плейлисті")
    else:
        playlist.append(song)


# Видалення з перевіркою
def remove_song(playlist, song):
    if song in playlist:
        playlist.remove(song)
    else:
        print("Пісні немає в плейлисті")


# Пошук по фрагменту назви
def find_songs(playlist, part):
    for song in playlist:
        if part in song:
            print(song)


# Перемішування
def shuffle_playlist(playlist):
    random.shuffle(playlist)
    print("Плейлист перемішано")


# Відображення відсортованого списку без зміни оригіналу
def show_sorted(playlist):
    if playlist == []:
        print("Плейлист порожній")
    else:
        temp = playlist.copy()
        temp.sort()
        for i in range(len(temp)):
            print(i + 1, " - ", temp[i])


playlist = []

# Цикл з вибором дії
while True:
    show_options()
    choice = input("Оберіть опцію: ").strip()
    if choice == "1":
        show_playlist(playlist)
    elif choice == "6":
        break
    elif choice == "2":
        song = get_song()
        add_song(playlist, song)
    elif choice == "3":
        song = get_song()
        remove_song(playlist, song)
    elif choice == "4":
        part = input("Введіть частину назви: ").strip().lower()
        find_songs(playlist, part)
    elif choice == "5":
        shuffle_playlist(playlist)
    elif choice == "7":
        show_sorted(playlist)
