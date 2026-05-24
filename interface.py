import pygame
import sys
from game import creating_board, place_ships_randomly, shoot, all_ships_sunk
from bot import random_bot, hunter_bot

# настройки
CELL_SIZE = 40
MARGIN = 60
GAP = 80
BOARD_SIZE = 10

# цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (100, 149, 237)
RED = (220, 50, 50)
GREEN = (50, 200, 50)
DARK_BLUE = (30, 60, 120)

# размер окна
WINDOW_WIDTH = MARGIN * 2 + CELL_SIZE * BOARD_SIZE * 2 + GAP
WINDOW_HEIGHT = MARGIN * 2 + CELL_SIZE * BOARD_SIZE + 100

def draw_board(screen, board, left_x, top_y, hide_ships=False):
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            x = left_x + col * CELL_SIZE
            y = top_y + row * CELL_SIZE
            shot = board["shot_setka"][row][col]
            if shot == "hit":
                color = RED
            elif shot == "miss":
                color = GRAY
            elif board["ship_setka"][row][col] == 1 and not hide_ships:
                color = DARK_BLUE
            else:
                color = BLUE
            pygame.draw.rect(screen, color, (x, y, CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(screen, BLACK, (x, y, CELL_SIZE, CELL_SIZE), 1)

def draw_text(screen, text, x, y, color=BLACK):
    font = pygame.font.SysFont("Arial", 22)
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))
    draw_labels(screen, player_x, boards_y)
    draw_labels(screen, computer_x, boards_y)

def draw_labels(screen, left_x, top_y):
    font = pygame.font.SysFont("Arial", 16)
    # номера колонок сверху
    for col in range(BOARD_SIZE):
        text = font.render(str(col), True, BLACK)
        screen.blit(text, (left_x + col * CELL_SIZE + 15, top_y - 25))
    # номера строк слева
    for row in range(BOARD_SIZE):
        text = font.render(str(row), True, BLACK)
        screen.blit(text, (left_x - 20, top_y + row * CELL_SIZE + 12))

pygame.init()
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Морской бой")

# создаём поля
player_board = creating_board()
computer_board = creating_board()
place_ships_randomly(player_board)
place_ships_randomly(computer_board)

# позиции полей
player_x = MARGIN
computer_x = MARGIN + CELL_SIZE * BOARD_SIZE + GAP
boards_y = MARGIN + 40

# состояние игры
player_turn = True
game_over = False
message = "Твой ход — кликни по правому полю!"
computer_last_hits = []

# главный цикл
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and player_turn and not game_over:
            mx, my = pygame.mouse.get_pos()
            # проверяем кликнули ли по правому полю
            col = (mx - computer_x) // CELL_SIZE
            row = (my - boards_y) // CELL_SIZE
            if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
                result = shoot(computer_board, row, col)
                if result == "already":
                    message = "Сюда уже стреляли! Выбери другую клетку."
                elif result == "hit":
                    message = "Попал! Стреляй ещё раз!"
                    if all_ships_sunk(computer_board):
                        message = "Ты победил!"
                        game_over = True
                elif result == "miss":
                    message = "Промах! Ход компьютера..."
                    player_turn = False
                    

        # ход компьютера
        if not player_turn and not game_over:
            pygame.time.wait(800)
            result, row, col = hunter_bot(player_board, computer_last_hits)
            if result == "hit":
                computer_last_hits.append((row, col))
                message = f"Компьютер попал в ({row},{col})! Твой ход."
            else:
                computer_last_hits = []
                message = f"Компьютер промахнулся. Твой ход!"
            if all_ships_sunk(player_board):
                message = "Компьютер победил! 😢"
                game_over = True
            player_turn = True

    screen.fill(WHITE)

    # подписи
    draw_text(screen, "Твоё поле", player_x + 120, MARGIN - 20)
    draw_text(screen, "Поле противника", computer_x + 80, MARGIN - 20)
    draw_text(screen, message, MARGIN, WINDOW_HEIGHT - 50, color=(0, 0, 180))

    # рисуем поля
    draw_board(screen, player_board, player_x, boards_y, hide_ships=False)
    draw_board(screen, computer_board, computer_x, boards_y, hide_ships=True)

    pygame.display.flip()