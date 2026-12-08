# Напишіть функцію яка виводить на екран цитати(на
# трьох рядках з лапками)
# “Don't let the noise of others' opinions
# drown out your own inner voice.”
# Steve Job
# Використовуючи цю функцію виведіть цитати 3 рази
#
# def quote ():
#     print("\"Don't let the noise of others' opinions\ndrown out your own inner voice.\"")
#     print("\t\t\t\t\t\tSteve Jobs")
#
# quote()
# quote()
# quote()

# Завдання 2
# Напишіть функцію, яка розраховує вартість доставки
# Параметри: вартість замовлення
# Логіка:
# ● якщо вартість замовлення більше 1000 грн –
# доставка безкоштовна
# ● якщо менше – доставка 80 грн
# Результат: число, вартість доставки
# Розставте рядки коду у правильному порядку

# # блок 4
# def calculate_delivery(order_price):
#     # блок 1
#     if order_price >= 1000:
#         result = 0
#     # блок 5
#     else:
#         result = 80
#     # блок 2
#     return result
#
# # блок 3
# delivery = calculate_delivery(1500)
# print(delivery)

# Завдання 3
# Напишіть функцію, яка просить користувача ввести
# додатнє число(вік, вартість тощо). Якщо користувач
# вводить від’ємне число, то продовжувати запитувати
# Параметри: текст підказки(можете використати його у
# функції input)
# Результат: число, додатнє число, яке ввів користувач
# Є код, який використовує цю функцію, використайте
# його для перевірки


# def get_positive_number(prompt):
#     while True:
#         age = int(input(prompt))
#         if age >= 0:
#             return age
#             break
#         else:
#             print("Число не може бути від'ємне")
#
# age = get_positive_number("Введіть ваш вік: ")
# print("Ваш вік:", age)

# Завдання 4
# Використовуючи функції з завдання 2 та завдання 3,
# напишіть таку програму
# Користувач вводить вартість замовлення(якщо число
# від’ємне, то запитати ще раз)
# Виведіть ціну доставки та загальну ціну до сплати


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80
    return result


def get_positive_number(prompt):
    while True:
        user_order = int(input(prompt))
        if user_order >= 0:
            return user_order
            break
        else:
            print("Число не може бути від'ємне")


order = get_positive_number("Введіть вартість замовлення: ")
delivery = calculate_delivery(order)
print("Сума замовлення - ", order, "\nСума доставки - ", delivery)
