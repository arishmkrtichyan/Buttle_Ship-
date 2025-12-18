import os

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def empty_board(rows=10, columns=10):
  
    return [[" ~ " for _ in range(columns)] for _ in range(rows)]

def draw_board(board):
    
    letters = "  A  B  C  D  E  F  G  H  I  J"
    print(letters)
    for i, row in enumerate(board):
        row_number = f"{i+1:2}"
        line = "".join(row)
        print(row_number + line)

def play_screen(player_board, enemy_board):
    
    clear_screen()
    print("=== BATTLESHIP ===\n")
    print("Enemy Board:")
    draw_board(enemy_board)
    print("\nYour Board:")
    draw_board(player_board)
