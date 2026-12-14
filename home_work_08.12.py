# Завдання 1
# Напишіть функцію, яка відображає наступний текст
# “Don't compare yourself with anyone in this world…
# if you do so, you are insulting yourself.”
# Bill Gates

# def quote ():
#     print("\"Don't compare yourself with anyone in this world…\nif you do so, you are insulting yourself.\"")
#     print("\t\t\t\t\t\t\tBill Gates")

# quote()

# Завдання 2
# Напишіть функцію, яка відображає пустий(лише межі)
# або заповнений квадрат.
# Параметри:
# ● int – довжина сторони
# ● str – символ для заповнення
# ● bool - логічна змінна(назвіть її is_full) чи квадрат має
# бути заповненим

# def square (length,symbol,full):
#     line = ((symbol + " ")*length).rstrip()
#     if full == True:
#         for i in range(length):
#             print(line)

#     # В мене не вийшло зробити ідеальний квадрат, це найближше до ідеалу
#     else:
#         print(line)
#         inner_spaces = " " * (2 * length - 4)
#         for i in range(length-2):
#             print(symbol,inner_spaces,symbol)
#         print(line)
#
# square(4,"*",True)

# Завдання 3
# У кав’ярні подають такі напої
# ● Еспресо – 60 грн
# ● Американо – 75 грн
# ● Капучино – 90 грн
# ● Латте – 100 грн
# Напишіть функцію, яка повертає вартість замовлення
# Параметри:
# ● int – кількість чашок кави
# ● str – назва кави
# Результат: int, вартість замовлення
# Напишіть також функцію яка показує меню кав’ярні
# Використовуючи ці функції напишіть програму з таким
# функціоналом
# 1. показати меню
# 2. замовити каву
# 3. вихід


# Зробила 1 функцію, щоб не дублювати меню або не писати його вище
def menu(amount, item):
    # Списки
    coffe = ["Еспресо", "Американо", "Капучино", "Латте"]
    coffe_price = [60, 75, 90, 100]
    # На випадок показування цілого меню
    if item == "All":
        for i in range(len(coffe)):
            print(coffe[i], "\t\t", coffe_price[i], " грн.")
    # Якщо введена назва напою, перевіряємо чи є така
    elif item in coffe:
        temp = coffe.index(item)
        return coffe_price[temp] * amount
    # Якщо такої назви немає
    else:
        print("Невідома назва кави!")
        return 0


while True:
    choise = int(input("1. показати меню\n2. замовити каву\n3. вихід\n"))

    if choise == 1:
        # Якщо показуємо ціле меню - передаємо "заглушки" 0 і ол
        menu(0, "All")

    # Якщо замовляється кава - питаємо додаткову інформацію
    elif choise == 2:
        item = input("Введіть назву: ")
        amount = int(input("Введіть кількість: "))
        print("Вартість замовлення - ", menu(amount, item), "грн")

    elif choise == 3:
        break
