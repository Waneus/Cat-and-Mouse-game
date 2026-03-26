import random

#var
row = 10
column = 10
turn_rat = 1
turn_cat = 1

def create_board():

    board = [["." for _ in range(column)] for _ in range(row)]
    return board

board = create_board()

def random_initial_pos():

    pos_x = random.randint(0, 9)
    pos_x_2 = random.randint(0, 9)

    pos_y = random.randint(0, 9)
    pos_y_2 = random.randint(0, 9)

    flag = (9,9)

    while pos_x_2 == pos_x and pos_y_2 == pos_y:

        pos_x_2 = random.randint(0, 9)
        pos_y_2 = random.randint(0, 9)

    obj1 = (pos_y, pos_x)      # mouse
    obj2 = (pos_y_2, pos_x_2)  # cat
    obj3 = flag                #cheese

    return obj1, obj2, obj3

def movements(pos):

    old_pos = pos
    general_moves = [(1,0),(0,1),(-1,0),(0,-1)]

    #input an option
    while True:
                        
        option = int(input(f"Select an Option:\n1 = Up\n2 = Down\n3 = Right\n4 = Left"))

        if option == 1:
                new_pos = (pos[0] + general_moves[2][0], pos[1] + general_moves[2][1])

        elif option == 2:
                new_pos = (pos[0] + general_moves[0][0], pos[1] + general_moves[0][1])

        elif option == 3:
                new_pos = (pos[0] + general_moves[1][0], pos[1] + general_moves[1][1])

        elif option == 4:
                new_pos = (pos[0] + general_moves[3][0], pos[1] + general_moves[3][1])

        else:
                print("Please try again with a valid number")
                continue

        #check if the move is legal
        if 0 <= new_pos[0] < row and 0 <= new_pos[1] < column:
            return new_pos, old_pos
        
        else:
            print("That move is out limits! Try again with another move.")
            continue

mouse, cat, cheese = random_initial_pos()

def show_board(board):

    for element in board:
        print(" ".join(element))


def initial_pos(board, mouse, cat, cheese):

    board[mouse[0]][mouse[1]] = "🐭"
    board[cat[0]][cat[1]] = "🐱"
    board[cheese[0]][cheese[1]] = "🧀"
    return board

def new_board(value1, value0):

    board[value0[0]][value0[1]] = "."
    board[value1[0]][value1[1]] = "🐭"
    board[cat[0]][cat[1]] = "🐱"
    board[cheese[0]][cheese[1]] = "🧀"
    return board

def turn_manager():

    initial_pos(board,mouse, cat, cheese)
    print(f"Is turn number {turn_number}\nTurn of the {player}")
    turn_number = turn_number + 1

    while True:
            
        show_board(board)
        turn_manager("Mouse!", turn_rat) 
        mouse, old_mouse = movements(mouse)
        new_board(mouse, old_mouse)


# def main():
#     board = create_board()
#     mouse, cat, cheese = random_initial_pos()
#     initial_pos(board, mouse, cat)
#     show_board(board)
#     game_over(mouse, cat)

# main()