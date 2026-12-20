# Завдання 1
# Напишіть функцію, яка отримує ім’я студента та
# виводить повідомлення:
# «You are welcome, [студент]»
# За замовчуванням, має бути ваше ім’я

# def welcome_text (name = "Hanna") ->None:
#     print (f"You are welcome, {name}")
#
# Перевірка
# welcome_text("Anton")
# welcome_text()

# Завдання 2
# Напишіть функцію, яка отримує два числа як
# параметри та тип операції, що з ними можна зробити:
# ● Якщо він add, то поверніть суму чисел
# ● Якщо diff, то поверніть різницю чисел
# ● Якщо mult, то поверніть добуток чисел
# ● Якщо щось інше, виведіть інформацію про помилку
# За замовчуванням add

# # Функція
# def calculator (num1: int, num2: int, action: str = "add" ) -> int:
#     if action == "add":
#         return num1 + num2
#     elif action == "diff":
#         return num1 - num2
#     elif action == "mult":
#         return num1 * num2
#     else:
#         print ("Невідома дія")
#         return None
#
# # Перевірка
# check_calc = calculator(1,6,"wrong_action")
# print(check_calc)
# check_calc = calculator(8,6)
# print(check_calc)

# Завдання 3
# Напишіть функцію, яка отримує назву свята та список
# гостей(за замовчуванням порожній).
# Виведіть кожному гостю повідомлення:
# «[ім’я], you are invited to [назва свята]»
# Якщо гостей немає, то потрібно вивести No guests


def invitation(ivent: str, guests: list = None) -> None:
    if guests is None:
        print("No guests")
        return
    for guest in guests:
        print(f"{guest},you are invited to {ivent}")


invitation("New year party", ["Tom", "Mary", "Robert"])
invitation("Easter")
