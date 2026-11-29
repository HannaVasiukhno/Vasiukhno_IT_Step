# Завдання 1
# Створіть список чисел [1, 8, -5, 9]
# ● Виведіть на екран елементи цього списку
# ● Збільшіть кожне число в 3 рази та виведіть результат
# ● Замініть усі числа більші 10 на 0 та виведіть
# результат

# numbers = [1,8,-5,9]
# print(numbers)
#
# for i in range(len(numbers)):
#     numbers[i] *=3
#
# print(numbers)
#
# for i in range(len(numbers)):
#     if numbers[i] > 10:
#         numbers[i] = 0
#
# print(numbers)

# Завдання 2
# Користувач вводить числа, поки не введе -1.
# Збережіть усі ці числа в список. Виведіть їхню кількість,
# суму, мінімальне, максимальне та середнє.
# Скористайтесь функціями min, max, sum, len

# user_list = []
#
# # Ввід
# while True:
#     temp = int(input("Введіть число"))
#     if temp == -1:
#         break
#
#     user_list.append(temp)
#
# # Вивід
# print("Введений список: ", user_list)
# print("Кількість елементів: ", len(user_list))
# print("Сума елементів: ", sum(user_list))
# print("Мінімум: ", min(user_list))
# print("Міаксимум: ", max(user_list))
# print("Середнье: ", sum(user_list) / len(user_list))

# Завдання 3
# Користувач вводить числа, поки не введе 0. Створіть
# два нових списки: з додатніми та від’ємними числами.
# Виведіть елементи обох списків на екран.
# Виправіть помилку в коді
# while True:
#     number = int(input("Введіть число (0 для завершення): "))
#
#     positive = [] <--- списки треба створювати перед циклом
#     negative = []
#
#     if number < 0: <---- не той знак
#         positive.append(number)
#     else:
#         negative.append(number) <--- немає умови для закінчення
#
# print("Додатні числа:", positive)
# print("Від'ємні числа:", negative)

# # Виправлений код
# positive = []
# negative = []
#
# while True:
#     number = int(input("Введіть число (0 для завершення): "))
#
#     if number == 0:
#         break
#     elif number > 0:
#         positive.append(number)
#     else:
#         negative.append(number)
#
# print("Додатні числа:", positive)
# print("Від'ємні числа:", negative)

# Завдання 4
# Користувач вводить зарплати співробітників, поки не
# введе -1. Після чого вводить відсоток на який треба
# збільшити усім зарплату.
# Виведіть нові зарплати

# salaries = []
#
# # Ввід зарплат
# while True:
#     number = int(input("Введіть з/п (-1 для завершення): "))
#
#     if number == -1:
#          break
#     salaries.append(number)
#
# number = int(input("Введіть відсоток підвищення з/п: "))
#
# # Розрахунок
# for i in range(len(salaries)):
#     salaries[i] = salaries[i] + salaries[i] / 100 * number
#
# # вивід результату
# print("Нові зарплати: ", salaries)

# Завдання 5
# Користувач вводить кількість днів, після чого
# температуру повітря кожного дня.
# Збережіть температури у список
# Для кожного дня порахуйте різницю температур з
# попереднім днем.
# Виправіть помилку в коді

# days = int(input("Введіть кількість днів: "))
#
# for i in range(days):
#     temperatures = [] <--- список треба робити перед циклом
#     temperature = float(input(f"Введіть температуру за {i + 1}-й день: "))
#     temperatures.append(temperature)
#
# print("Температури:", temperatures)
#
# for i in range(days): <-- починати цикл треба з 2го дня
#     difference = temperatures[i] - temperatures[i - 1]
#     print(f"Різниця температур за {i + 1}-й день: {difference}")

# Виправлений код
# days = int(input("Введіть кількість днів: "))
# temperatures = []
#
# for i in range(days):
#     temperature = float(input(f"Введіть температуру за {i + 1}-й день: "))
#     temperatures.append(temperature)
#
# print("Температури:", temperatures)
#
# for i in range(1,days):
#     difference = temperatures[i] - temperatures[i - 1]
#     print(f"Різниця температур за {i + 1}-й день: {difference}")

# Завдання 6
# Створіть застосунок банк. Є список з рахунками клієнтів.
# Користувач вибирає одну з команд
# ● Додати клієнта
# ● Видалити клієнта
# ● Поповнити рахунок
# ● Зняти кошти
# ● Вихід
# При додаванні клієнта, добавте рахунок в 0грн в
# кінець списку.
# В інших випадках запросіть ID(індекс) клієнта і якщо
# він вірний, то проведіть операцію

# print("Додати клієнта - 1\nВидалити клієнта - 2\nПоповнити рахунок - 3\nЗняти кошти - 4\nВихід - 5")
# clients = []
#
# while True:
#     user_choise = int(input(""))
#     if user_choise == 5:
#         break
#     elif user_choise == 1:
#         clients.append(0)
#         continue
#
#     user_id = int(input("Введіть номер клієнта: "))
#     if user_id >=len(clients):
#         print("Клієнт не знайдений")
#         break
#
#     if user_choise == 2:
#         clients.pop(user_id)
#     elif user_choise == 3:
#         transaction = float(input("Ведіть суму поповнення: "))
#         clients[user_id] += transaction
#     elif user_choise == 4:
#         transaction = float(input("Ведіть суму зняття: "))
#         if transaction <= clients[user_id]:
#             clients[user_id] -= transaction
#         else:
#             print("Недостатньо коштів")

# Створіть за стосунок магазин. Є список з цінами
# товарів.
# Користувач обирає одну з дій
# ● Додати товар до кошика
# ● Видалити товар з кошика
# ● Очистити кошик
# ● Вивести загальну ціну
# ● Вихід
# Де потрібно, користувач вводить ID(індекс) товару та
# його кількість

# Змінні
product_items = ["Зірка", "Олень", "Сніжинка"]
product_prices = [100, 200, 50]
order_sum = []  # окремий список для суми замовлення
order_items = []  # окремий для назв товарів (щоб відобразити у п.4)

while True:
    # Меню показую кожного разу перед вибором, бо губиться
    print("Додати товар до кошика - 1\nВидалити товар з кошика - 2\nОчистити кошик - 3")
    print("Вивести загальну ціну - 4\nВихід - 5")
    user_action = int(input())
    if user_action == 5:
        break
    elif user_action == 1:
        print("Введіть код товару:")
        # показую що є в наявності
        for i in range(len(product_items)):
            print(f"{i}\t{product_items[i]}\t\t{product_prices[i]} грн.")
        user_order = int(input())
        # перевіряю чи є такие код
        if user_order >= len(product_items):
            print("Невідомий товар")
            continue
        amount = int(input("Введіть кількість: "))
        order_sum.append(product_prices[user_order] * amount)
        order_items.append(product_items[user_order])

    elif user_action == 4:
        for i in range(len(order_items)):
            print(f"{i}\t{order_items[i]}\t-\t{order_sum[i]} грн.")
        print("\t\t\tСума замовлення: ", sum(order_sum), " грн")

    elif user_action == 3:
        order_items.clear()
        order_sum.clear()
        print("Кошик очищено")

    elif user_action == 2:
        deleted_code = int(
            input("Введіть порядковий номер товару у кошику для видаленя: ")
        )
        order_items.pop(deleted_code)
        order_sum.pop(deleted_code)
