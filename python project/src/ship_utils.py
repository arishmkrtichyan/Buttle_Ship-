# ship_utils.py

import random
from coordinates_utils import check_coordinates  
from board_utils import draw_board              

def mark_surrounding(board, cells):

    for row_index, col_index in cells:
        for i in range(row_index-1, row_index+2):
            for j in range(col_index-1, col_index+2):
                if 0 <= i < len(board) and 0 <= j < len(board[0]) and board[i][j] == " ~ ":
                    board[i][j] = " O "

def can_place_ship(board, start_row, start_col, length, direction):

    ship_cells = []
    for k in range(length):
        if direction == "right":
            r, c = start_row, start_col + k
        elif direction == "left":
            r, c = start_row, start_col - k
        elif direction == "down":
            r, c = start_row + k, start_col
        elif direction == "up":
            r, c = start_row - k, start_col
        else:
            return None
        if not (0 <= r < len(board) and 0 <= c < len(board[0])) or board[r][c] == " ■ ":
            return None
        ship_cells.append((r, c))

  
    for r, c in ship_cells:
        for i in range(r-1, r+2):
            for j in range(c-1, c+2):
                if 0 <= i < len(board) and 0 <= j < len(board[0]):
                    if board[i][j] == " ■ " and (i, j) not in ship_cells:
                        return None
    return ship_cells

def place_single_ships(board, count):
   
    placed = 0
    while placed < count:
        draw_board(board)
        coord_input = input(f"Enter coordinate for single-cell ship ({placed+1}/{count}): ").upper()
        result = check_coordinates(coord_input)
        if not result:
            print("Invalid coordinate! Try again.")
            continue
        r, c = result
        if board[r][c] != " ~ ":
            print("Cannot place ship here!")
            continue
        board[r][c] = " ■ "
        mark_surrounding(board, [(r, c)])
        placed += 1

def place_multiple_ship(board, length):
   
    placed = False
    while not placed:
        draw_board(board)
        coord_input = input(f"Enter start coordinate for {length}-cell ship: ").upper()
        start_coord = check_coordinates(coord_input)
        if not start_coord:
            print("Invalid coordinate! Try again.")
            continue
        r, c = start_coord
        direction = input("Enter direction (up/down/left/right): ").lower()
        ship_cells = can_place_ship(board, r, c, length, direction)
        if not ship_cells:
            print("Cannot place ship here! Try again.")
            continue
        for rr, cc in ship_cells:
            board[rr][cc] = " ■ "
        mark_surrounding(board, ship_cells)
        placed = True
