import random
from game import creating_board, place_ships_randomly, shoot, all_ships_sunk

def random_bot(board):
    # стреляем пока не найдём клетку в которую ещё не стреляли
    all_cells = []
    for row in range(10):
        for col in range(10):
            if board["shot_setka"][row][col] == None:
                all_cells.append((row, col))
    row, col = random.choice(all_cells)
    return shoot(board, row, col), row, col

def chess_bot(board):
    # стреляем только в клетки где сумма строки и колонки чётная
    all_cells = []
    for row in range(10):
        for col in range(10):
            if board["shot_setka"][row][col] == None and (row + col) % 2 == 0:
                all_cells.append((row, col))
    if len(all_cells) == 0:
        return random_bot(board)
    row, col = random.choice(all_cells)
    return shoot(board, row, col), row, col

def hunter_bot(board, last_hits):
    # есть попадания - стреляем рядом
    if len(last_hits) > 0:
        for (r, c) in last_hits:
            for (nr, nc) in [(r-1,c),(r+1,c),(r,c-1),(r,c+1)]:
                if 0 <= nr <= 9 and 0 <= nc <= 9:
                    if board["shot_setka"][nr][nc] == None:
                        return shoot(board, nr, nc), nr, nc
    # нет попаданий или все соседи проверены - стреляем случайно
    all_cells = []
    for row in range(10):
        for col in range(10):
            if board["shot_setka"][row][col] == None:
                all_cells.append((row, col))
    row, col = random.choice(all_cells)
    return shoot(board, row, col), row, col

def play_one_game(bot1, bot2):
    board1 = creating_board()
    board2 = creating_board()
    place_ships_randomly(board1)
    place_ships_randomly(board2)
    moves = 0
    last_hits1 = []
    last_hits2 = []
    while True:
        # ход бота 1
        result, row, col = bot1(board2, last_hits1) if bot1 == hunter_bot else bot1(board2)
        moves += 1
        if result == "hit":
            last_hits1.append((row, col))
        elif result == "miss":
            last_hits1 = []
        if all_ships_sunk(board2):
            return moves, "bot1"
        # ход бота 2
        result, row, col = bot2(board1, last_hits2) if bot2 == hunter_bot else bot2(board1)
        moves += 1
        if result == "hit":
            last_hits2.append((row, col))
        elif result == "miss":
            last_hits2 = []
        if all_ships_sunk(board1):
            return moves, "bot2"

def simulate(bot1, bot2, games=100):
    results = []
    bot1_wins = 0
    bot2_wins = 0
    for i in range(games):
        moves, winner = play_one_game(bot1, bot2)
        results.append(moves)
        if winner == "bot1":
            bot1_wins += 1
        else:
            bot2_wins += 1
    print(f"Партий сыграно: {games}")
    print(f"Бот 1 побед: {bot1_wins}")
    print(f"Бот 2 побед: {bot2_wins}")
    print(f"Среднее ходов: {sum(results) / len(results):.1f}")
    print(f"Минимум ходов: {min(results)}")
    print(f"Максимум ходов: {max(results)}")
    return results

if __name__ == "__main__":
    import matplotlib.pyplot as plt

    print("Случайный vs Случайный:")
    results_random = simulate(random_bot, random_bot, games=1000)

    print("\nШахматный vs Случайный:")
    results_chess = simulate(chess_bot, random_bot, games=1000)

    print("\nОхотник vs Случайный:")
    results_hunter = simulate(hunter_bot, random_bot, games=1000)

    plt.figure(figsize=(10, 6))
    plt.hist(results_random, bins=20, alpha=0.5, label="Случайный")
    plt.hist(results_chess, bins=20, alpha=0.5, label="Шахматный")
    plt.hist(results_hunter, bins=20, alpha=0.5, label="Охотник")
    plt.xlabel("Количество ходов")
    plt.ylabel("Количество партий")
    plt.title("Сравнение стратегий ботов")
    plt.legend()
    plt.savefig("results.png")
    print("\nГрафик сохранён в results.png")