import random
import os


def ig_pole(board):
    print("  ", end="")
    for i in range(1, len(board) + 1):
        print(i, end=" ")
    print()

    for i in range(len(board)):
        print(i + 1, end=" ")
        for j in range(len(board)):
            print(board[i][j], end=" ")
        print()

def check_win(board, player):
    n = len(board)

    for row in board:
        if all(cell == player for cell in row):
            return True

    for col in range(n):
        if all(board[row][col] == player for row in range(n)):
            return True

    if all(board[i][i] == player for i in range(n)):
        return True

    if all(board[i][n - 1 - i] == player for i in range(n)):
        return True

    return False

def board_full(board):
    for row in board:
        if "." in row:
            return False
    return True

def robot(board):
    pys_pole = []
    for r in range(len(board)):
        for c in range(len(board)):
            if board[r][c] == ".":
                pys_pole.append((r, c))
    return random.choice(pys_pole)

def stats(rejim, pole, winner):
    if not os.path.exists(".venv/stats"):
        os.makedirs(".venv/stats")

    path = os.path.join(".venv/stats", "stats.txt")

    with open(path, "a", encoding="utf-8") as f:
        f.write(f"режим={rejim} | размер={pole} | победитель={winner}\n")


while True:

    print("Выберите режим игры:")
    print("1 - Игрок против игрока")
    print("2 - Игрок против робота")
    rejim = input("Введите номер режима: ")

    while rejim not in ["1", "2"]:
        rejim = input("Неверный выбор. Введите 1 или 2: ")

    player = random.choice(["X", "O"])
    print(f"Первым ходит игрок: {player}")

    while True:
        pole = int(input("Введите размер игрового поля (3-9): "))
        if 3 <= pole <= 9:
            break
        print("Некорректный размер, попробуйте снова.")

    board = [["." for _ in range(pole)] for _ in range(pole)]

    winner = None

    while True:
        ig_pole(board)

        if rejim == "2" and player == "O":
            print("Робот делает ход.")
            r, c = robot(board)
            board[r][c] = "O"

        else:
            while True:
                move = input(f"Ход игрока {player}. Введите строку и столбец (например: 1 2): ").split()

                if len(move) != 2 or not all(item.isdigit() for item in move):
                    print("Некорректный ввод! Введите два числа через пробел.")
                    continue

                r, c = map(int, move)

                if r < 1 or r > pole or c < 1 or c > pole:
                    print("Некорректный ход! Попробуйте снова.")
                    continue

                if board[r - 1][c - 1] != ".":
                    print("Клетка уже занята! Попробуйте снова.")
                    continue

                board[r - 1][c - 1] = player
                break

        if check_win(board, player):
            ig_pole(board)
            print(f"Игрок {player} победил!")
            winner = player
            break

        if board_full(board):
            ig_pole(board)
            print("Ничья!")
            winner = "ничья"
            break

        player = "O" if player == "X" else "X"

    stats(rejim, pole, winner)

    again = input("Хотите сыграть ещё раз? (да/нет): ").lower()
    if again != "да":
        break
