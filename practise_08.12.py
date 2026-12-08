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


# def calculate_delivery(order_price):
#     if order_price >= 1000:
#         result = 0
#     else:
#         result = 80
#     return result
#
#
def get_positive_number(prompt):
    while True:
        user_order = int(input(prompt))
        if user_order >= 0:
            return user_order
            break
        else:
            print("Число не може бути від'ємне")


#
# order = get_positive_number("Введіть вартість замовлення: ")
# delivery = calculate_delivery(order)
# print("Сума замовлення - ", order, "\nСума доставки - ", delivery)


# Завдання 5
# Напишіть функцію, яка відображає горизонтальну або
# вертикальну лінію.
# Параметри:
# ● int - довжина лінії
# ● str - символ для заповнення
# ● bool - логічна змінна(назвіть її is_horizontal) чи
# робити лінію горизонтальною
# Приклад роботи:
# ● ім’я_функції(7, “*”, True) – горизонтальна лінія з
# семи зірочок
# ● ім’я_функції(5, “|”, False) – вертикальна лінія з 5
# паличок
#
# def line (length, symb, is_horizontal):
#     if is_horizontal:
#         print(symb*length)
#     else:
#         print("\n".join([symb] * length))
#
# line(6, "|", False)

# Завдання 6
# У кінотеатрі діє акція, при купівлі від 4 квитків
# знижка 10%
# У кінотеатрі також є 2 види квитків:
# ● звичайний – 150 грн
# ● VIP – 250 грн
# Напишіть функцію яка повертає вартість замовлення
# Параметри:
# ● int – кількість квитків
# ● str – тип квитків(звичайний або VIP)
# Результат: float, вартість покупки
# З допомогою цієї функції(та можливо функцій з
# попередніх завдань) напишіть програму
# Програма має такі опції
# 1. показати ціни на квитки
# 2. купити квитки
# 3. вихід
# Користувач обирає варіант з меню поки не натисне
# вихід
# За потреби можете написати додаткові функції


def ticket_cost(amount, ticket_type):
    if ticket_type == "VIP":
        cost = amount * 250
    else:
        cost = amount * 150

    if amount > 4:
        cost = cost - (cost / 100 * 10)

    return cost


while True:
    choice = int(input("1. показати ціни на квитки\n2. купити квитки\n3. вихід\n"))
    if choice == 3:
        break
    elif choice == 1:
        print("Звичайний – 150 грн\nVIP – 250 грн")
    elif choice == 2:
        amount = get_positive_number("Введіть кількість білетів: ")
        ticket_type = input("Введіть тип білетів (VIP/notVIP)")
        cost = ticket_cost(amount, ticket_type)
        print("До сплати: ", cost, " грн")
