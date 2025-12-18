# coordinates_utils.py

from user_utils import user_choice
from ship_utils import place_single_ships, place_multiple_ship

def check_coordinates(coord):
  
    if len(coord) < 2 or len(coord) > 3:
        print("Enter 2 or 3 symbols (e.g., A5)")
        return None

    row_letter = coord[0].upper()
    column_number = coord[1:]

    allowed_letters = 'A B C D E F G H I J'
    if row_letter not in allowed_letters:
        print("Letter must be A-J")
        return None

    if not column_number.isdigit() or int(column_number) < 1 or int(column_number) > 10:
        print("Number must be 1-10")
        return None

    row_index = ord(row_letter) - ord('A')
    column_index = int(column_number) - 1

    return row_index, column_index

def choose_coordinates(player_board):
 
    count = user_choice()
    if count is None:
        print("No ships to place.")
        return

    if count == 4:
        place_single_ships(player_board, count)
    else:
        for _ in range(count):
            place_multiple_ship(player_board, count)

    print(f"{count} ships placed.")

