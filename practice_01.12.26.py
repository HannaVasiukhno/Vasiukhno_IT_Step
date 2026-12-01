# Завдання 1
# Створіть список кольорів [“black”, “yellow”, “blue”]
# ● Виведіть усі кольори(через цикл)
# ● Виведіть кольори які починаються на b
# ● Виведіть кольори де більше 5-ти літер
# ● Добавте кольори red, green, purple
# ● Зробіть усі слова в списку upper
# ● Видаліть blue
# ● Відсортуйте список в алфавітному порядку
# ● У списку що вийшов виведіть елементи у форматі:
# ○ 1. колір
# ○ 2. колір

# print("Пункт 1")
# colors = ['black','yellow','blue']
#
# for color in colors:
#     print(color)
#
# print("Пункт 2")
# for color in colors:
#     if color[0] == 'b':
#         print(color)
#
# print("Пункт 3")
# for color in colors:
#     if len(color) > 5:
#         print(color)
#
# print("Пункт 4")
# colors.append("red")
# colors.append("green")
# colors.append("purple")
# print(colors)
#
# print("Пункт 5")
# for i in range(len(colors)):
#     colors[i] = colors[i].upper()
#
# print(colors)
#
# print("Пункт 6")
# colors.remove('BLUE')
# print(colors)
#
# print("Пункт 7")
# colors.sort()
# print(colors)
#
# print("Пункт 8")
# for i in range(len(colors)):
#     print(i+1,".",colors[i])

# Завдання 2
# Користувач вводить слова через пропуск. Потрібно до
# кожного слова добавити ** на початку та в кінці і вивести
# результат через кому.
# Приклад: **яблуко**, **груша**, **персик**

sentense = input("Введіть слова: ").split(" ")

for i in range(len(sentense)):
    sentense[i] = "**" + sentense[i] + "**"

sentense = ", ".join(sentense)
print(sentense)
