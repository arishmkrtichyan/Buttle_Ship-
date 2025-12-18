user_ship_count = {
    1: 4,
    2: 3,
    3: 2,
    4: 1,
}

def draw_menu():
    print("\nChoose ship type to place:")
    print(f"1 — 1-cell ships (left: {user_ship_count[1]})")
    print(f"2 — 2-cell ships (left: {user_ship_count[2]})")
    print(f"3 — 3-cell ships (left: {user_ship_count[3]})")
    print(f"4 — 4-cell ships (left: {user_ship_count[4]})")
    print("Press Q to finish (when all ships are placed)")

def user_choice():
    while True:
        draw_menu()
        key = input("Your choice: ").strip().lower()
        if key == "q":
            if all(v == 0 for v in user_ship_count.values()):
                return None
            else:
                print("You still have ships to place!")
                continue
        if not key.isdigit():
            continue
        choice = int(key)
        if choice not in user_ship_count:
            continue
        if user_ship_count[choice] == 0:
            print("All ships of this type are already placed!")
            continue
        user_ship_count[choice] -= 1
        return choice
