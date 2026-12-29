def print_board(board):
    for row in board:
        print("|" + "|".join(row) + "|")
    print("-" * 15)
    print(" 1 2 3 4 5 6 7")

def drop_disc(board, col, disc):
    for row in reversed(board):
        if row[col] == ' ':
            row[col] = disc
            return True
    return False

def check_win(board, disc):
    # Horizontal
    for r in range(6):
        for c in range(4):
            if board[r][c] == disc and board[r][c+1] == disc and board[r][c+2] == disc and board[r][c+3] == disc:
                return True
    # Vertical
    for r in range(3):
        for c in range(7):
            if board[r][c] == disc and board[r+1][c] == disc and board[r+2][c] == disc and board[r+3][c] == disc:
                return True
    # Positive diagonal
    for r in range(3):
        for c in range(4):
            if board[r][c] == disc and board[r+1][c+1] == disc and board[r+2][c+2] == disc and board[r+3][c+3] == disc:
                return True
    # Negative diagonal
    for r in range(3, 6):
        for c in range(4):
            if board[r][c] == disc and board[r-1][c+1] == disc and board[r-2][c+2] == disc and board[r-3][c+3] == disc:
                return True
    return False

def is_board_full(board):
    return all(cell != ' ' for row in board for cell in row)

def play_connect4():
    board = [[' ' for _ in range(7)] for _ in range(6)]
    turn = 0
    players = [('Player 1', 'X'), ('Player 2', 'O')]
    
    print("Welcome to Connect 4!")
    print_board(board)
    
    while True:
        player_name, disc = players[turn % 2]
        try:
            col_input = input(f"{player_name} ({disc}), choose column (1-7): ")
            col = int(col_input) - 1
            if col < 0 or col > 6:
                print("Invalid column. Choose between 1 and 7.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue
            
        if not drop_disc(board, col, disc):
            print("Column is full! Choose another column.")
            continue
            
        print_board(board)
        
        if check_win(board, disc):
            print(f"Congratulations, {player_name} ({disc}) wins!")
            break
            
        if is_board_full(board):
            print("It's a draw!")
            break
            
        turn += 1

if __name__ == "__main__":
    play_connect4()
