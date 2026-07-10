# Tic Tac Toe Game
def print_board(board):
    print()
    for i in range(3):
        print(f" {board[i*3]} | {board[i*3+1]} | {board[i*3+2]}")
        if i < 2:
            print("---+---+---")
    print()

def check_win(board, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8], # rows
        [0,3,6], [1,4,7], [2,5,8], # columns
        [0,4,8], [2,4,6]           # diagonals
    ]
    for wc in win_conditions:
        if board[wc[0]] == board[wc[1]] == board[wc[2]] == player:
            return True
    return False

def tic_tac_toe():
    board = [" "] * 9
    current_player = "X"
    moves = 0

    print("Welcome to Tic Tac Toe!")
    print_board(board)

    while True:
        move = input(f"Player {current_player}, enter your move (1-9): ")

        if not move.isdigit() or int(move) not in range(1,10):
            print("Invalid input! Enter a number between 1 and 9.")
            continue

        move = int(move) - 1

        if board[move] != " ":
            print("That spot is taken! Try again.")
            continue

        board[move] = current_player
        moves += 1

        print_board(board)

        if check_win(board, current_player):
            print(f"🎉 Player {current_player} wins!")
            break

        if moves == 9:
            print("It's a draw!")
            break

        current_player = "O" if current_player == "X" else "X"

tic_tac_toe()
