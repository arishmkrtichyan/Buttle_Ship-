# bot_generation.py

import random
from ship_utils import can_place_ship, mark_surrounding

class SmartBot:
    def __init__(self):
        self.possible_moves = [(r,c) for r in range(10) for c in range(10)]
        self.last_hit = None
        self.target_stack = []

    def make_move(self, player_board):
        if self.target_stack:
            r, c = self.target_stack.pop()
        else:
            r, c = random.choice(self.possible_moves)
            self.possible_moves.remove((r, c))

        if player_board[r][c] == " ■ ":
            player_board[r][c] = " ✹ "
            self.add_adjacent_targets(r, c)
            outcome = "hit"
        else:
            player_board[r][c] = " X "
            outcome = "miss"
        return r, c, outcome

    def add_adjacent_targets(self, r, c):
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if 0<=nr<10 and 0<=nc<10:
                self.target_stack.append((nr,nc))
