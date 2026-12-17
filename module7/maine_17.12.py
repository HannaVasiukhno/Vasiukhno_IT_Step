def board() -> list:
    battle_field = ([" ", " ", " "], [" ", " ", " "], [" ", " ", " "])
    return battle_field


def user_turn(board: list):
    row = int(input("Введіть номер рядка: "))
    col = int(input("Введіть номер стовбця: "))
    symbol = input("Введіть символ: ")
    board[row][col] = symbol


def check_win(board: list) -> str:
    if board != " " and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]


battle_field = board()
user_turn(battle_field)
print(battle_field)
