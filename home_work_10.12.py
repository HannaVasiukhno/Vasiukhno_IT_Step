# Завдання 1
# Напишіть програму менеджера витрат
# Функціонал:
# 1. показати всі витрати(лише числа)
# 2. додати нову витрату
# 3. показати найбільшу витрату
# 4. показати відсоток витрат більших за певне
# число
# 5. вихід
# Для кожного пункту(окрім виходу) напишіть
# відповідну функцію.
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● отримати додатне число від користувач


def show_options() -> None:
    """Виводить список доступних пунктів меню"""
    print("1. показати всі витрати(лише числа)")
    print("2. додати нову витрату")
    print("3. показати найбільшу витрату")
    print("4. показати відсоток витрат більших за певне число")
    print("5. вихід")


def show_list(costs: list) -> None:
    """Виводить список витрат або повідомлення, якщо він порожній"""
    if len(costs) == 0:
        print("Список пустий")
    else:
        print(costs)


def add_cost(costs: list, cost: int) -> None:
    """Додає нову витрату в кінець списку"""
    costs.append(cost)


def max_cost(costs: list) -> None:
    """Виводить найбільшу витрату зі списку"""
    if len(costs) == 0:
        print("Список пустий")
    else:
        temp = max(costs)
        print(temp)


def percent(costs: list, num: int) -> None:
    """Виводить відсоток витрат, які більші за задане число"""
    if len(costs) == 0:
        print("Список пустий")
        return
    temp = 0
    for cost in costs:
        if cost > num:
            temp += 1
    print(temp / len(costs) * 100, "%")


def proper_cost() -> int:
    """Запитує та повертає додатне число"""
    while True:
        temp = int(input("Введіть суму витрат: "))
        if temp > 0:
            return temp
        print("Введіть число більше нуля")


costs = []

while True:
    show_options()
    choice = int(input("Введіть дію: "))
    if choice == 5:
        break
    elif choice == 1:
        show_list(costs)
    elif choice == 2:
        temp = proper_cost()
        add_cost(costs, temp)
    elif choice == 3:
        max_cost(costs)
    elif choice == 4:
        temp = proper_cost()
        percent(costs, temp)
