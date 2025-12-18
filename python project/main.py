from src.gameplay import game_loop
import curses

if __name__ == "__main__":
    curses.wrapper(game_loop)