import sys

def print_board(board):
    print(board[0] + " " + board[1] + " " + board[2] + " " + " " + " " + "0 1 2")
    print(board[3] + " " + board[4] + " " + board[5] + " " + " " + " " + "3 4 5")
    print(board[6] + " " + board[7] + " " + board[8] + " " + " " + " " + "6 7 8")
    print("")
    return board

def is_game_over(board):
    #Horizontal
    for i in range(0, 9, 3):
        b = board[i]
        mynum = 2
        for j in range(1, 3):
            if b != "." and board[i+j] == b:
                mynum-=1
        if mynum == 0:
            return True, True
    #Vertical
    for i in range(0, 3):
        b = board[i]
        mynum = 2
        for j in range(3, 9, 3):
            if b != "." and board[i+j] == b:
                mynum-=1
        if mynum == 0:
            return True, True
    #Diagonals
    if board[0] != "." and board[0] == board[4] and board[4] == board[8]:
        return True, True
    if board[2] != "." and board[2] == board[4] and board[4] == board[6]:
        return True, True
    rnum = 0
    for p in board:
        if p == ".":
            rnum += 1
    if rnum == 0:
        return True, False
    return False, False

def possible_next_boards(board, player):
    myboards = []
    if player == "X":
        for i in range(0, 9):
            if board[i] == ".":
                myboards.append(board[:i] + "X" + board[i + 1:])
    else:
        for i in range(0, 9):
            if board[i] == ".":
                myboards.append(board[:i] + "O" + board[i + 1:])
    return myboards

def min_step(board, player):
    x, y = is_game_over(board)
    if x == True and y == True:
        return 1, board
    elif x == True and y == False:
        return 0, board
    if player == "X": newplayer = "O"
    else: newplayer = "X"
    results = list()
    for next_board in possible_next_boards(board, player):
        results.append(max_step(next_board, newplayer))
    return min(results)

def max_step(board, player):
    x, y = is_game_over(board)
    if x == True and y == True:
        return -1, board
    elif x == True and y == False:
        return 0, board
    if player == "X": newplayer = "O"
    else: newplayer = "X"
    results = list()
    for next_board in possible_next_boards(board, player):
        results.append(min_step(next_board, newplayer))
    return max(results)

def max_move(board, player):
    newplayer = "."
    x, y = is_game_over(board)
    if x == True and y == True:
        return -1, board
    elif x == True and y == False:
        return 0, board
    if player == "X": newplayer = "O"
    else: newplayer = "X"
    results = list()
    ml = possible_next_boards(board, player)
    for next_board in ml:
        results.append(min_step(next_board, newplayer))
    m = max(results)
    ind = results.index(m)
    return ml[ind], results

myboard = (sys.argv[1])
myfirst = "N"
empty = 0
for i in myboard:
    if i != ".":
        empty+=1
if empty == 0:
    comp = input("Should I be X or O? ")
else:
    myfirst = "Y"
    if empty % 2 == 0:
        comp = "X"
    else:
        comp = "O"
myplayer = ""
if comp == "X": 
    myplayer = "O"
    myfirst = "Y"
else: 
    myplayer = "X"
print("")
spacelist = []
for j in range(0, 9):
    if myboard[j] == ".":
        spacelist.append(str(j))
mystate = False
if myfirst == "Y":
    while mystate == False:
        print("Current Board: ")
        print_board(myboard)
        mymove, myresults = max_move(myboard, comp)
        for i in range(0, len(myresults)):
            n, m = myresults[i]
            if n == 0:
                print("Moving at " + str(spacelist[i]) + " results in a tie.")
            elif n == 1:
                print("Moving at " + str(spacelist[i]) + " results in a win.")
            elif n == -1:
                print("Moving at " + str(spacelist[i]) + " results in a loss.")
        myboard = mymove
        newspacelist = []
        nume = -1
        for j in range(0, 9):
            if mymove[j] == ".":
                newspacelist.append(str(j))
        for k in range(0, len(spacelist)):
            if spacelist[k] not in newspacelist:
                nume = spacelist[k]
        spacelist = newspacelist
        print("\n" + "I choose space " + nume + "." + "\n")
        x, y = is_game_over(myboard)
        mystate = x
        if x == True and y == True:
            print("Current Board: ")
            print_board(myboard)
            print("I win!" + "\n")
            break
        elif x == True and y == False:
            print("Current Board: ")
            print_board(myboard)
            print("We tied!" + "\n")
            break
    #######################################################3
        print("Current Board: ")
        print_board(myboard)
        spacelist = []
        for j in range(0, 9):
            if myboard[j] == ".":
                spacelist.append(str(j))
        print("You can move to any of these spaces: " + ', '.join(spacelist) + ".")
        yourinput = input("Your choice? ")
        print("")
        spacelist.remove(yourinput)
        myboard = myboard[:int(yourinput)] + myplayer + myboard[int(yourinput) + 1:]
        x, y = is_game_over(myboard)
        mystate = x
        if x == True and y == True:
            print("Current Board: ")
            print_board(myboard)
            print("I win!" + "\n")
        elif x == True and y == False:
            print("Current Board: ")
            print_board(myboard)
            print("We tied!" + "\n")
else:
    while mystate == False:
        print("Current Board: ")
        print_board(myboard)
        spacelist = []
        for j in range(0, 9):
            if myboard[j] == ".":
                spacelist.append(str(j))
        print("You can move to any of these spaces: " + ', '.join(spacelist) + ".")
        yourinput = input("Your choice? ")
        print("")
        spacelist.remove(yourinput)
        myboard = myboard[:int(yourinput)] + myplayer + myboard[int(yourinput) + 1:]
        x, y = is_game_over(myboard)
        mystate = x
        if x == True and y == True:
            print("Current Board: ")
            print_board(myboard)
            print("I win!" + "\n")
            break
        elif x == True and y == False:
            print("Current Board: ")
            print_board(myboard)
            print("We tied!" + "\n")
            break
##############################################
        print("Current Board: ")
        print_board(myboard)
        mymove, myresults = max_move(myboard, comp)
        for i in range(0, len(myresults)):
            n, m = myresults[i]
            if n == 0:
                print("Moving at " + str(spacelist[i]) + " results in a tie.")
            elif n == 1:
                print("Moving at " + str(spacelist[i]) + " results in a win.")
            elif n == -1:
                print("Moving at " + str(spacelist[i]) + " results in a loss.")
        myboard = mymove
        newspacelist = []
        nume = -1
        for j in range(0, 9):
            if mymove[j] == ".":
                newspacelist.append(str(j))
        for k in range(0, len(spacelist)):
            if spacelist[k] not in newspacelist:
                nume = spacelist[k]
        spacelist = newspacelist
        print("\n" + "I choose space " + nume + "." + "\n")
        x, y = is_game_over(myboard)
        mystate = x
        if x == True and y == True:
            print("Current Board: ")
            print_board(myboard)
            print("I win!" + "\n")
        elif x == True and y == False:
            print("Current Board: ")
            print_board(myboard)
            print("We tied!" + "\n")
