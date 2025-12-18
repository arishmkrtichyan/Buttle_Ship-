# gameplay.py

from board_utils import empty_board, play_screen, draw_board
from coordinates_utils import check_coordinates, choose_coordinates
from ship_utils import mark_surrounding
from hit_utils import mark_hit
from bot_generation import SmartBot

PLAYER_SHIPS = 10

def game_loop():
    player_board = empty_board()
    bot_board = empty_board()

    print("Place your ships first!")
    choose_coordinates(player_board)

    bot = SmartBot()
    place_bot_ships(bot_board)

    print("All ships placed! Battle begins!")
    input("Press Enter to continue...")

    while True:
        # Ход игрока
        draw_boards(player_board, bot_board)
        while True:
            coord_input = input("Enter coordinate to shoot (e.g., A5) or Q to quit: ")
            if coord_input.lower() == "q":
                return
            result = check_coordinates(coord_input)
            if not result:
                continue
            r, c = result
            break

        if bot_board[r][c] == " ■ ":
            mark_hit(bot_board, r, c)
            print("Hit!")
        else:
            bot_board[r][c] = " X "
            print("Miss!")

        if check_game_over(bot_board):
            print("You won! All enemy ships destroyed!")
            break

        # Ход бота
        row, col, outcome = bot.make_move(player_board)
        print(f"Bot {outcome} at {chr(row+65)}{col+1}")
        if check_game_over(player_board):
            print("Bot won! All your ships destroyed!")
            break

def draw_boards(player_board, bot_board):
    print("\nEnemy Board:")
    draw_board(bot_board)
    print("\nYour Board:")
    draw_board(player_board)

def place_bot_ships(board):
    import random
    lengths = [4,3,3,2,2,2,1,1,1,1]
    directions = ["up","down","left","right"]
    from ship_utils import can_place_ship
    for length in lengths:
        while True:
            r = random.randint(0,9)
            c = random.randint(0,9)
            d = random.choice(directions)
            cells = can_place_ship(board, r, c, length, d)
            if cells:
                for rr,cc in cells:
                    board[rr][cc] = " ■ "
                mark_surrounding(board, cells)
                break

def check_game_over(board):
    for row in board:
        if " ■ " in row:
            return False
    return True

def start_game():
    game_loop()

if __name__ == "__main__":
    start_game()
