# hit_utils.py

def mark_hit(board, row, col, ship_cells=None, symbol_hit="✹"):
    if ship_cells:
        board[row][col] = symbol_hit
        if all(board[r][c] == symbol_hit for r, c in ship_cells):
            for r, c in ship_cells:
                for i in range(r-1, r+2):
                    for j in range(c-1, c+2):
                        if 0 <= i < 10 and 0 <= j < 10 and board[i][j] not in (symbol_hit, "X"):
                            board[i][j] = "X"
    else:
        board[row][col] = symbol_hit
        for i in range(row-1, row+2):
            for j in range(col-1, col+2):
                if 0 <= i < 10 and 0 <= j < 10 and board[i][j] not in (symbol_hit, "X"):
                    board[i][j] = "X"
