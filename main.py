from hidpi_tk import DPIAwareTk
import tkinter as tk
import os
import io
import json
from platformdirs import user_data_dir
from pathlib import Path
import random
from PIL import Image, ImageTk
import cairosvg

DATA_DIR = user_data_dir('pysweeper', 'AttakDoge')
print(DATA_DIR)
SCRIPT_DIR = Path(__file__).resolve().parent

icons_svg = []
icons = []

DEFAULT_DATA = {
    'wins': 0,
    'losses': 0,
    'streak': 0,
    'longest_streak_win': 0,
    'longest_streak_loss': 0,
    'last_outcome': 'win'
}

def get_svg_icon(filename: str, size=38):
    # Returns the svg called filename, will still require conversion to a tkinter compatible object
    if filename == "":
        raise ValueError("filename cannot be empty")
    img = cairosvg.svg2png(url=Path(os.path.join(SCRIPT_DIR, "icons", filename+".svg")), output_width=size, output_height=size)
    return img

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
    
def preload_icons():
    # process svgs into pngs
    for name in range(9): # get number icons
        icons_svg.append(get_svg_icon(str(name))) # 0-8
    icons_svg.append(get_svg_icon("unopen")) # 9
    icons_svg.append(get_svg_icon("flag")) # 10
    icons_svg.append(get_svg_icon("question")) # 11
    icons_svg.append(get_svg_icon("mine")) # 12
    icons_svg.append(get_svg_icon("fail")) # 13

    # process pngs into tkinter compatible objects
    for png in icons_svg: 
        tk_image = ImageTk.PhotoImage(data=png)
        icons.append(tk_image)
    

def make_grid(rows=10, columns=10, mines=10):
    if rows*columns <= mines:
        raise ValueError("Not enough grid blocks to fit the specified number of mines")
    grid = [[0 for _ in range(columns)] for _ in range(rows)]
    reveal = [[9 for _ in range(columns)] for _ in range(rows)]
    mines_left = mines
    while mines_left > 0:
        row = random.randint(0, rows-1)
        col = random.randint(0, columns-1)
        if grid[row][col] == -1:
            mines_left += 1
        grid[random.randint(0, rows-1)][random.randint(0,columns-1)] = 12
        mines_left -= 1
    for x in range(rows):
        for y in range(columns):
            mine_count = 0
            if grid[x][y] == 12: continue
            if rows == 1:
                if columns == 1:
                    pass
                elif y == 0:
                    if grid[x][y+1] == 12: mine_count += 1
                elif y == columns-1:
                    if grid[x][y-1] == 12: mine_count += 1
                else:
                    if grid[x][y-1] == 12: mine_count += 1
                    if grid[x][y+1] == 12: mine_count += 1
            elif x == 0:
                if columns == 1:
                    pass
                elif y == 0:
                    if grid[x][y+1] == 12: mine_count += 1
                    if grid[x+1][y] == 12: mine_count += 1
                    if grid[x+1][y+1] == 12: mine_count += 1
                elif y == columns-1:
                    if grid[x][y-1] == 12: mine_count += 1
                    if grid[x+1][y] == 12: mine_count += 1
                    if grid[x+1][y-1] == 12: mine_count += 1
                else:
                    if grid[x][y-1] == 12: mine_count += 1
                    if grid[x][y+1] == 12: mine_count += 1
                    if grid[x+1][y] == 12: mine_count += 1
                    if grid[x+1][y+1] == 12: mine_count += 1
                    if grid[x+1][y-1] == 12: mine_count += 1
            elif x == rows-1:
                if columns == 1:
                    pass
                elif y == 0:
                    if grid[x][y+1] == 12: mine_count += 1
                    if grid[x-1][y] == 12: mine_count += 1
                    if grid[x-1][y+1] == 12: mine_count += 1
                elif y == columns-1:
                    if grid[x][y-1] == 12: mine_count += 1
                    if grid[x-1][y] == 12: mine_count += 1
                    if grid[x-1][y-1] == 12: mine_count += 1
                else:
                    if grid[x][y-1] == 12: mine_count += 1
                    if grid[x][y+1] == 12: mine_count += 1
                    if grid[x-1][y] == 12: mine_count += 1
                    if grid[x-1][y+1] == 12: mine_count += 1
                    if grid[x-1][y-1] == 12: mine_count += 1
            else:
                if columns == 1:
                    pass
                elif y == 0:
                    if grid[x][y+1] == 12: mine_count += 1
                    if grid[x+1][y] == 12: mine_count += 1
                    if grid[x+1][y+1] == 12: mine_count += 1
                    if grid[x-1][y] == 12: mine_count += 1
                    if grid[x-1][y+1] == 12: mine_count += 1
                elif y == columns-1:
                    if grid[x][y-1] == 12: mine_count += 1
                    if grid[x+1][y] == 12: mine_count += 1
                    if grid[x+1][y-1] == 12: mine_count += 1
                    if grid[x-1][y] == 12: mine_count += 1
                    if grid[x-1][y-1] == 12: mine_count += 1
                else:
                    if grid[x][y-1] == 12: mine_count += 1
                    if grid[x][y+1] == 12: mine_count += 1
                    if grid[x+1][y] == 12: mine_count += 1
                    if grid[x+1][y+1] == 12: mine_count += 1
                    if grid[x+1][y-1] == 12: mine_count += 1
                    if grid[x-1][y] == 12: mine_count += 1
                    if grid[x-1][y+1] == 12: mine_count += 1
                    if grid[x-1][y-1] == 12: mine_count += 1
            grid[x][y] = mine_count

    return grid, reveal

def button_click():
    print("clicked")

def draw_grid(grid_frame: tk.Frame, to_draw):
    for child in grid_frame.winfo_children():
        child.destroy()
        
    ocols, orows = grid_frame.grid_size()
    for ocol in range(ocols):
        grid_frame.columnconfigure(ocol, weight=0, uniform="")
    for orow in range(orows):
        grid_frame.rowconfigure(orow, weight=0, uniform="")

    for row in range(len(to_draw)):
        for col in range(len(to_draw[0])):
            #image = ImageTk.PhotoImage(data=icons[to_draw[row][col]])
            image = icons[to_draw[row][col]]
            btn = tk.Button(grid_frame, image=image, relief="flat", borderwidth=0, highlightthickness=0, command=button_click)
            btn.image = image
            btn.grid(row=row, column=col)
            #btn.bind("<Button-1>", button_click)

init()

rows = 10
columns = 10

grid, revealed = make_grid(rows, columns)
'''
for x in range(10):
    for y in range(10):
        print(str(grid[x][y]) + " ", end="")
    print()
'''

root = DPIAwareTk()
root.title("pysweeper")

preload_icons()

width = columns * 38 * 2
height = rows * 38 * 2
root.geometry(str(width)+"x"+str(height))

game_frame = tk.Frame(root)
game_frame.pack(padx=76, pady=76)

draw_grid(game_frame, grid)

root.mainloop()