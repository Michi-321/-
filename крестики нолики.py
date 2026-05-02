board = [[" " for _ in range(3)] for _ in range(3)]

def print_board():
    print("\n  0 1 2")
    for i in range(3):
        print(i, " ".join(board[i]))
    print()

def check_win(player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False

def is_draw():
    return all(cell != " " for row in board for cell in row)

def make_move(player):
    while True:
        try:
            x, y = map(int, input(f"Ход игрока {player} (строка столбец): ").split())

            if x < 0 or x > 2 or y < 0 or y > 2:
                print("Координаты вне диапазона (0–2)")
                continue

            if board[x][y] != " ":
                print("Клетка уже занята")
                continue

            board[x][y] = player
            break

        except ValueError:
            print("Введите два числа через пробел")


def game():
    current_player = "X"

    while True:
        print_board()
        make_move(current_player)

        if check_win(current_player):
            print_board()
            print(f"Победил {current_player}!")
            break

        if is_draw():
            print_board()
            print("Ничья!")
            break

        current_player = "O" if current_player == "X" else "X"

game()