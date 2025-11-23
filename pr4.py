import random
import os
from datetime import datetime


def init_stats():
    """Создаёт директорию и файл статистики, если их нет."""
    os.makedirs("stats", exist_ok=True)
    stats_path = "stats/game_stats.txt"

    if not os.path.exists(stats_path):
        with open(stats_path, "w", encoding="utf-8") as f:
            f.write("Статистика игры Крестики-Нолики\n")
            f.write("------------------------------\n\n")

    return stats_path


def write_stats(result):
    """Записывает результат игры в stats/game_stats.txt"""
    stats_file = init_stats()
    with open(stats_file, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} — {result}\n")


def show_stats():
    """Показывает содержимое файла статистики."""
    stats_file = init_stats()

    print("\n===== СТАТИСТИКА ИГР =====\n")
    with open(stats_file, "r", encoding="utf-8") as f:
        print(f.read())
    print("===========================\n")


def create_board(size):
    return [["." for _ in range(size)] for _ in range(size)]


def print_board(board):
    size = len(board)
    print("  " + " ".join(str(i+1) for i in range(size)))
    for i in range(size):
        print(str(i+1), " ".join(board[i]))


def check_win(board, player):
    size = len(board)
    
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(size):
        if all(board[row][col] == player for row in range(size)):
            return True
    if all(board[i][i] == player for i in range(size)):
        return True
    if all(board[i][size - 1 - i] == player for i in range(size)):
        return True

    return False


def check_draw(board):
    return all(cell != "." for row in board for cell in row)


def get_valid_board_size():
    while True:
        try:
            size = int(input("Введите размер игрового поля (3-9): "))
            if 3 <= size <= 9:
                return size
            print("Некорректный размер. Повторите ввод.")
        except ValueError:
            print("Ошибка: введите число.")


def get_move(player, size, board):
    while True:
        try:
            move = input(f"Ход игрока {player}. Введите строку и столбец (например: 1 3): ")
            r, c = map(int, move.split())

            if not (1 <= r <= size and 1 <= c <= size):
                print("Координаты вне диапазона.")
                continue

            if board[r - 1][c - 1] != ".":
                print("Клетка занята, выберите другую.")
                continue

            return r - 1, c - 1

        except ValueError:
            print("Введите два числа через пробел.")


def play_game():
    size = get_valid_board_size()
    board = create_board(size)

    current_player = random.choice(["X", "O"])
    print(f"\nСлучайно выбран первый игрок: {current_player}\n")

    while True:
        print_board(board)
        r, c = get_move(current_player, size, board)
        board[r][c] = current_player

        if check_win(board, current_player):
            print_board(board)
            print(f"Игрок {current_player} победил!\n")
            write_stats(f"Победил игрок {current_player}")
            break

        if check_draw(board):
            print_board(board)
            print("Ничья!\n")
            write_stats("Ничья")
            break

        current_player = "O" if current_player == "X" else "X"

def main_menu():
    print("""
========== МЕНЮ ==========
1 — Новая игра
2 — Показать статистику
3 — Выход
==========================
""")

    while True:
        choice = input("Выберите пункт меню: ")

        if choice == "1":
            play_game()
        elif choice == "2":
            show_stats()
        elif choice == "3":
            print("До свидания!")
            break
        else:print("Неверный ввод, попробуйте снова.")

if __name__ == "__main__":
    init_stats()
    main_menu()