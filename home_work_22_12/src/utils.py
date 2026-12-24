import src.config


def board() -> list:
    """Створення чистого поля для гри
    :return list (поле гри)"""

    # Тут заміну на константу не зробила, бо дуже довгий рядок виходить
    battle_field = ([" ", " ", " "], [" ", " ", " "], [" ", " ", " "])
    return battle_field


def user_turn(board: list, turn: int) -> None:
    """Параметри: list - агтуальне ігрове поле, turn - номер ходу
    Отримання ходів від користувача, перевірка і запис. Х або 0 - регулюється автоматично
    """

    if turn % 2 == 0:
        symbol = src.config.SYMBOL_X
    else:
        symbol = src.config.SYMBOL_0
    while True:
        row = int(input(f"Введіть номер рядка (0,1,2) {symbol}: "))
        col = int(input("Введіть номер стовбця(0,1,2): "))
        if 0 <= row < 3 and 0 <= col < 3 and board[row][col] == src.config.EMPTY_SPACE:
            break
        print("Поле зайнято, або не існує")

    board[row][col] = symbol


def check_win(board: list) -> str:
    """Параметри: list - агтуальне ігрове поле
        Перевірка чи на даному етапі є переможець.
    Перевіряються діагоналі, рядки і стовбчики
    :return X, 0 або nobody"""

    if board[0][0] != src.config.EMPTY_SPACE and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    elif board[0][2] != src.config.EMPTY_SPACE and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]

    for i in range(3):
        if board[0][i] != src.config.EMPTY_SPACE and board[0][i] == board[1][i] == board[2][i]:
            return board[0][i]
        if board[i][0] != src.config.EMPTY_SPACE and board[i][0] == board[i][1] == board[i][2]:
            return board[i][0]
    return "nobody"


def no_future(board: list) -> bool:
    """Параметри: list - агтуальне ігрове поле
        Перевірка чи можлива перемога на даному етапі гри.
    Перевіряються діагоналі, рядки та стовбці.
    Якщо на лінії є одночасно і Х і 0 - лінія зараховується як заблокована.
    Перемога неможлива при наявності 8 заблокованих ліній
    :return Bool"""

    block_lines = 0
    line_D1 = [board[0][0], board[1][1], board[2][2]]
    line_D2 = [board[0][2], board[1][1], board[2][0]]
    if src.config.SYMBOL_X in line_D1 and src.config.SYMBOL_0 in line_D1:
        block_lines += 1
    if src.config.SYMBOL_X in line_D2 and src.config.SYMBOL_0 in line_D2:
        block_lines += 1

    for i in range(3):
        line_D3 = [board[0][i], board[1][i], board[2][i]]
        if src.config.SYMBOL_X in line_D3 and src.config.SYMBOL_0 in line_D3:
            block_lines += 1
        line_D4 = [board[i][0], board[i][1], board[i][2]]
        if src.config.SYMBOL_X in line_D4 and src.config.SYMBOL_0 in line_D4:
            block_lines += 1

    if block_lines == 8:
        return True
    return False


def show_board(board: list) -> None:
    """Параметри: list - агтуальне ігрове поле
    Показується актуальне поле гри в зручній формі"""

    for i in range(3):
        print(board[i])


def main():
    """Функція гри. Створюється поле гри, та лічильник ходів.
    Перед кожним ходом, повідомленям про перемогу або нічию показується актуальне поле.
    Гра закінчується або перемогою, або нічиєю"""

    game_board = board()
    turn = 0
    while True:
        show_board(game_board)
        user_turn(game_board, turn)
        winner = check_win(game_board)
        if winner != "nobody":
            show_board(game_board)
            print("Переміг ", winner)
            break
        turn += 1
        if no_future(game_board):
            show_board(game_board)
            print("Немає можливості перемогти у жодного гравця. Нічия")
            break
