import random #встроенная библиотека питона, которая умеет генерировать случайные числа
#мы ее используем, чтобы случайно расставлять корабли и делать случайные выстрелы

# Размер поля
BOARD_SIZE = 10 # если переменная записана капсом, то она считается константой и ее нельзя менять в программе 

# Корабли: (количество, размер)
# список кораблей в игре
SHIPS = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]

def creating_board(): # функция создает одно пустое поле
    # здесь мы создали сетку кораблей 10х10, которая заполнена нулями
    ship_setka = []
    for row in range(BOARD_SIZE): # проходим 10 раз, создаем 10 строк 
        new_row = [] # каждый раз создаем новую пустую строку
        for col in range(BOARD_SIZE):  
            new_row.append(0) # проходим 10 раз, добавляем 10 нулей в строку 
        ship_setka.append(new_row) # готовую строку добавляем в сетку (0 - это пустая клетка)

    # здесь мы создали сетку выстрелов 10х10, которая заполнена None
    shot_setka = []
    for row in range(BOARD_SIZE):
        new_row = []
        for col in range(BOARD_SIZE):
            new_row.append(None)
        shot_setka.append(new_row)

    board = { # собираем все в словарь
        "ship_setka": ship_setka,
        "shot_setka": shot_setka,
        "ships": []
    }
    return board

def kletka_in_board(row, col): # проверяем что клетка внутри поля 
    if row < 0 or row >= BOARD_SIZE:
        return False
    if col < 0 or col >= BOARD_SIZE:
        return False
    return True 
         
def can_ship_place(board, row, col, size, horizontal):
    ship_kletka = []
    for i in range(size):
        if horizontal:
           new_row = row
           new_col = col + i
        else:
            new_row = row + i  
            new_col = col  
        ship_kletka.append((new_row, new_col))

    for (r, c) in ship_kletka:
        if not kletka_in_board(r,c): # проверяем клетка внутри поля или нет
            return False
        for row_shift in [-1, 0, 1]: # смотрим на соседние клетки вокруг клетки
            for col_shift in [-1, 0, 1]:
                neighbor_row = r + row_shift
                neighbor_col = c + col_shift
                # если сосед внутри поля
                if kletka_in_board(neighbor_row, neighbor_col):
                    # если там стоит корабль - нельзя ставить
                    if board["ship_setka"][neighbor_row][neighbor_col] == 1:
                        return False
    return True

def place_ship(board, row, col, size, horizontal):
    ship_kletka = [] # собираем клетки корабля
    for i in range(size):
        if horizontal:
            new_row = row
            new_col = col + i
        else:
            new_row = row + i
            new_col = col
        ship_kletka.append((new_row, new_col))
    
    for (r, c) in ship_kletka: # ставим 1 в каждую клетку корабля
        board["ship_setka"][r][c] = 1
    
    board["ships"].append(ship_kletka) # запоминаем корабль в списке 

def place_ships_randomly(board):
    for size in SHIPS:
        placed = False
        while not placed:
            # случайно выбираем строку от 0 до 9
            row = random.randint(0, BOARD_SIZE - 1)
            # случайно выбираем колонку от 0 до 9
            col = random.randint(0, BOARD_SIZE - 1)
            # случайно выбираем направление
            horizontal = random.choice([True, False])
            # проверяем можно ли поставить корабль
            if can_ship_place(board, row, col, size, horizontal):
                # если можно - ставим
                place_ship(board, row, col, size, horizontal)
                # говорим что корабль поставлен, цикл остановится
                placed = True


def shoot(board, row, col):
    # проверяем стреляли ли уже сюда
    if board["shot_setka"][row][col] != None:
        return "already"
    if board["ship_setka"][row][col] == 1:
        board["shot_setka"][row][col] = "hit"
        return "hit"
    else:
        board["shot_setka"][row][col] = "miss"
        return "miss"

def is_ship_sunk(board, ship):
    for (r, c) in ship:
        if board["shot_setka"][r][c] != "hit":
            return False
    return True

def all_ships_sunk(board):
    for ship in board["ships"]:
        if not is_ship_sunk(board, ship):
            return False
    return True

def print_board(board, hide_ships=False):
    print("  0 1 2 3 4 5 6 7 8 9")
    for row in range(BOARD_SIZE):
        line = str(row) + " "
        for col in range(BOARD_SIZE):
            shot = board["shot_setka"][row][col]
            if shot == "hit":
                line += "X "
            elif shot == "miss":
                line += ". "
            elif board["ship_setka"][row][col] == 1 and not hide_ships:
                line += "S "
            else:
                line += "~ "
        print(line)





