from hidpi_tk import DPIAwareTk
import tkinter as tk
from tkinter import messagebox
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

buttons = {}
first_click = True
rows = 10
columns = 10
mines = 10
game_active = True
tiles_left = 0
#dialog_active = False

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
    
def restart_game():
    # list global variables needed
    global game_active
    global grid
    global revealed
    global mines
    global rows
    global columns
    global first_click
    global game_frame
    global width
    global height
    global root

    width = columns * 38 * 2
    height = rows * 38 * 2
    root.geometry(str(width)+"x"+str(height))

    grid, revealed = make_grid(rows, columns, mines)
    #for x in range(10):
    #    for y in range(10):
    #        print(str(grid[x][y]) + " ", end="")
    #    print()
    init_draw_grid(game_frame, revealed)
    game_active = True
    first_click = True

def make_grid(rows=10, columns=10, mines=10):
    global tiles_left

    if rows*columns <= mines:
        raise ValueError("Not enough grid blocks to fit the specified number of mines")
    grid = [[0 for _ in range(columns)] for _ in range(rows)]
    reveal = [[9 for _ in range(columns)] for _ in range(rows)]
    mine_count = 0
    while mine_count < mines:
        row = random.randint(0, rows-1)
        col = random.randint(0, columns-1)
        if grid[row][col] == 12:
            continue
        grid[random.randint(0, rows-1)][random.randint(0,columns-1)] = 12

        counter = 0
        for x in grid:
            for y in x:
                if y == 12:
                    counter += 1
        mine_count = counter
        #print(str(counter) + " " + str(mines - counter))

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

    tiles_left = (rows * columns) - mines
    return grid, reveal

def press_surrounding_tiles(row, col):
    global grid

    if grid[row][col] == 0: # uncover tiles around if there is no mine nearby
        if len(grid) == 1:
            if col == 0: # use try and except here in case outlandish boards are used
                try: button_click(row, col+1)
                except:
                    pass
            elif col == len(grid[0]) - 1:
                try: button_click(row, col-1)
                except:
                    pass
            else:
                button_click(row, col+1)
                button_click(row, col-1)
        elif row == 0:
            if len(grid[0]) == 1:
                button_click(row + 1, col)
            elif col == 0:
                button_click(row, col + 1)
                button_click(row + 1, col)
                button_click(row + 1, col + 1)
            elif col == len(grid[0]) - 1:
                button_click(row, col - 1)
                button_click(row + 1, col)
                button_click(row + 1, col - 1)
            else:
                button_click(row, col + 1)
                button_click(row + 1, col)
                button_click(row + 1, col + 1)
                button_click(row, col - 1)
                button_click(row + 1, col - 1)
        elif row == len(grid) - 1:
            if len(grid[0]) == 1:
                button_click(row - 1, col)
            elif col == 0:
                button_click(row, col + 1)
                button_click(row - 1, col)
                button_click(row - 1, col + 1)
            elif col == len(grid[0]) - 1:
                button_click(row, col - 1)
                button_click(row - 1, col)
                button_click(row - 1, col - 1)
            else:
                button_click(row, col + 1)
                button_click(row - 1, col)
                button_click(row - 1, col + 1)
                button_click(row, col - 1)
                button_click(row - 1, col - 1)
        elif len(grid[0]) == 1:
            button_click(row - 1, col)
            button_click(row + 1, col)
        elif col == 0:
            button_click(row, col + 1)
            button_click(row + 1, col)
            button_click(row + 1, col + 1)
            button_click(row - 1, col)
            button_click(row - 1, col + 1)
        elif col == len(grid[0]) - 1:
            button_click(row, col - 1)
            button_click(row - 1, col)
            button_click(row - 1, col - 1)
            button_click(row + 1, col)
            button_click(row + 1, col - 1)
        else:
            button_click(row, col + 1)
            button_click(row, col - 1)
            button_click(row - 1, col)
            button_click(row + 1, col)
            button_click(row - 1, col + 1)
            button_click(row - 1, col - 1)
            button_click(row + 1, col + 1)
            button_click(row + 1, col - 1)

def check():
    #global dialog_active
    global game_active
    global tiles_left

    #counter = 0
    #for x in revealed:
    #    for y in x:
    #        if y == 9 or y == 10 or y == 11:
    #            counter += 1
    #print(str(tiles_left) + " " + str(counter - mines))
    
    #if dialog_active:
    #    return
    if tiles_left <= 0:
        #dialog_active = True
        game_active = False
        flag_image = icons[10]
        for x in range(len(grid)): # reveal locations of all mines by flagging
            for y in range(len(grid[0])):
                if grid[x][y] == 12:
                    revealed[x][y] = 10
                    buttons[(x, y)].config(image=flag_image)
                    buttons[(x, y)].image = flag_image
        play_again = messagebox.askyesno("Win!", "You win! Would you like to play again?")
        if play_again:
            restart_game()
        #dialog_active = False
        return
        

def btn_right_click(event, row, col):
    global game_active
    global first_click
    global revealed

    #print(str(event.x) + " " + str(event.y))
    #print(str(event.widget.winfo_width()) + " " + str(event.widget.winfo_height()))

    if 0 <= event.x < event.widget.winfo_width() and 0 <= event.y < event.widget.winfo_height() and game_active == True and not(first_click):
        if revealed[row][col] == 9:
            flag_image = icons[10]
            revealed[row][col] = 10
            buttons[(row, col)].config(image=flag_image)
            buttons[(row, col)].image = flag_image
        elif revealed[row][col] == 10:
            question_image = icons[11]
            revealed[row][col] = 11
            buttons[(row, col)].config(image=question_image)
            buttons[(row, col)].image = question_image
        elif revealed[row][col] == 11:
            unopen_image = icons[9]
            revealed[row][col] = 9
            buttons[(row, col)].config(image=unopen_image)
            buttons[(row, col)].image = unopen_image

def button_click(row, col, no_check=True):
    #print("("+str(row)+", "+str(col)+")") # debug
    # global variables so that we can access them here
    global grid
    global revealed
    global buttons
    global mines
    global icons
    global first_click
    global game_active
    global tiles_left

    if not(revealed[row][col] == 9) or not(game_active):
        return
    if first_click:
        if grid[row][col] == 12: # could be possibly improved by making it so that you start with open area?
            grid, revealed = make_grid(rows, columns, mines)
            button_click(row, col)
        else:
            first_click = False
            revealed[row][col] = grid[row][col]
            new_image = icons[revealed[row][col]]
            buttons[(row, col)].config(image=new_image)
            buttons[(row, col)].image = new_image
            press_surrounding_tiles(row, col)
            tiles_left -= 1
            return
    elif grid[row][col] == 12:
        game_active = False
        fail_image = icons[13]
        mines_image = icons[12]

        for x in range(len(grid)): # reveal locations of all mines, xy due to row & col already existing
            for y in range(len(grid[0])):
                if grid[x][y] == 12:
                    revealed[x][y] = 12
                    buttons[(x, y)].config(image=mines_image)
                    buttons[(x, y)].image = mines_image

        revealed[row][col] = 13
        buttons[(row, col)].config(image=fail_image) # set the one clicked on as fail
        buttons[(row, col)].image = fail_image

        play_again = messagebox.askyesno("Fail!", "You lose! Would you like to play again?")
        if play_again:
            restart_game()
        return
    else:
        revealed[row][col] = grid[row][col]
        new_image = icons[revealed[row][col]]
        buttons[(row, col)].config(image=new_image)
        buttons[(row, col)].image = new_image

    tiles_left -= 1
    press_surrounding_tiles(row, col)
    if not no_check:
        check()


def init_draw_grid(grid_frame: tk.Frame, to_draw):
    for child in grid_frame.winfo_children():
        child.destroy()
        
    ocols, orows = grid_frame.grid_size()
    for ocol in range(ocols):
        grid_frame.columnconfigure(ocol, weight=0, uniform="")
    for orow in range(orows):
        grid_frame.rowconfigure(orow, weight=0, uniform="")

    for row in range(len(to_draw)):
        for col in range(len(to_draw[0])):
            image = icons[to_draw[row][col]]
            btn = tk.Button(grid_frame, image=image, relief="flat", borderwidth=0, highlightthickness=0, command=lambda r=row, c=col: button_click(r, c, False))
            btn.image = image
            btn.bind("<ButtonRelease-3>", lambda event, r=row, c=col: btn_right_click(event, r, c))
            btn.bind("<ButtonRelease-2>", lambda event, r=row, c=col: btn_right_click(event, r, c)) # heard it will also be like this for specific users
            btn.grid(row=row, column=col)
            buttons[(row, col)] = btn

init()

grid, revealed = make_grid(rows, columns, mines)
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

init_draw_grid(game_frame, revealed)

root.mainloop()