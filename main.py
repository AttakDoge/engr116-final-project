from hidpi_tk import DPIAwareTk
import tkinter as tk
import os
import json
from platformdirs import user_data_dir
from pathlib import Path
import random

DATA_DIR = user_data_dir('pysweeper', 'AttakDoge')
print(DATA_DIR)
SCRIPT_DIR = Path(__file__).resolve().parent

DEFAULT_DATA = {
    'wins': 0,
    'losses': 0,
    'streak': 0,
    'longest_streak_win': 0,
    'longest_streak_loss': 0,
    'last_outcome': 'win'
}


def init():
    os.makedirs(DATA_DIR, exist_ok=True)
    data_file = Path(os.path.join(DATA_DIR, "data.json"))
    if not data_file.exists():
        try:
            with open(data_file, 'w') as file:
                json.dump(DEFAULT_DATA, file, indent=4)
        except Exception as e:
            print(f"Error, program cannot continue: {e}")
            raise SystemExit

def make_grid(rows=10, columns=10, mines=10):
    if rows*columns <= mines:
        raise ValueError("Not enough grid blocks to fit the specified number of mines")
    grid = [[0 for _ in range(columns)] for _ in range(rows)]
    mines_left = mines
    while mines_left > 0:
        row = random.randint(0, rows-1)
        col = random.randint(0, columns-1)
        if grid[row][col] == -1:
            mines_left += 1
        grid[random.randint(0, rows-1)][random.randint(0,columns-1)] = -1
        mines_left -= 1
    for x in range(rows):
        for y in range(columns):
            mine_count = 0
            if grid[x][y] == -1: continue
            if rows == 1:
                if columns == 1:
                    pass
                elif y == 0:
                    if grid[x][y+1] == -1: mine_count += 1
                elif y == columns-1:
                    if grid[x][y-1] == -1: mine_count += 1
                else:
                    if grid[x][y-1] == -1: mine_count += 1
                    if grid[x][y+1] == -1: mine_count += 1
            elif x == 0:
                if columns == 1:
                    pass
                elif y == 0:
                    if grid[x][y+1] == -1: mine_count += 1
                    if grid[x+1][y] == -1: mine_count += 1
                    if grid[x+1][y+1] == -1: mine_count += 1
                elif y == columns-1:
                    if grid[x][y-1] == -1: mine_count += 1
                    if grid[x+1][y] == -1: mine_count += 1
                    if grid[x+1][y-1] == -1: mine_count += 1
                else:
                    if grid[x][y-1] == -1: mine_count += 1
                    if grid[x][y+1] == -1: mine_count += 1
                    if grid[x+1][y] == -1: mine_count += 1
                    if grid[x+1][y+1] == -1: mine_count += 1
                    if grid[x+1][y-1] == -1: mine_count += 1
            elif x == rows-1:
                if columns == 1:
                    pass
                elif y == 0:
                    if grid[x][y+1] == -1: mine_count += 1
                    if grid[x-1][y] == -1: mine_count += 1
                    if grid[x-1][y+1] == -1: mine_count += 1
                elif y == columns-1:
                    if grid[x][y-1] == -1: mine_count += 1
                    if grid[x-1][y] == -1: mine_count += 1
                    if grid[x-1][y-1] == -1: mine_count += 1
                else:
                    if grid[x][y-1] == -1: mine_count += 1
                    if grid[x][y+1] == -1: mine_count += 1
                    if grid[x-1][y] == -1: mine_count += 1
                    if grid[x-1][y+1] == -1: mine_count += 1
                    if grid[x-1][y-1] == -1: mine_count += 1
            else:
                if columns == 1:
                    pass
                elif y == 0:
                    if grid[x][y+1] == -1: mine_count += 1
                    if grid[x+1][y] == -1: mine_count += 1
                    if grid[x+1][y+1] == -1: mine_count += 1
                    if grid[x-1][y] == -1: mine_count += 1
                    if grid[x-1][y+1] == -1: mine_count += 1
                elif y == columns-1:
                    if grid[x][y-1] == -1: mine_count += 1
                    if grid[x+1][y] == -1: mine_count += 1
                    if grid[x+1][y-1] == -1: mine_count += 1
                    if grid[x-1][y] == -1: mine_count += 1
                    if grid[x-1][y-1] == -1: mine_count += 1
                else:
                    if grid[x][y-1] == -1: mine_count += 1
                    if grid[x][y+1] == -1: mine_count += 1
                    if grid[x+1][y] == -1: mine_count += 1
                    if grid[x+1][y+1] == -1: mine_count += 1
                    if grid[x+1][y-1] == -1: mine_count += 1
                    if grid[x-1][y] == -1: mine_count += 1
                    if grid[x-1][y+1] == -1: mine_count += 1
                    if grid[x-1][y-1] == -1: mine_count += 1
            grid[x][y] = mine_count

    return grid


#init()

grid = make_grid()
for x in range(10):
    for y in range(10):
        print(str(grid[x][y]) + " ", end="")
    print()

#root = DPIAwareTk()
#root.title("pysweeper")
