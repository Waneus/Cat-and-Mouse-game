import random

pos_x_mouse = random.randint(0,9)
pos_x_cat = random.randint(0,9)

pos_y_mouse = random.randint(0,9)
pos_y_cat = random.randint(0,9)

rat = (pos_y_mouse, pos_x_mouse)
cat = (pos_y_cat, pos_x_cat)
row = 10
column = 10

board = [["." for _ in range(column)]for _ in range(row)]

if pos_x_cat == pos_x_mouse and pos_y_cat == pos_y_mouse:
    pos_x_mouse = random.randint(0,9)

board[rat[0]][rat[1]] = "🐭"
board[cat[0]][cat[1]] = "🐱"

for element in board:
    print(" ".join(element))