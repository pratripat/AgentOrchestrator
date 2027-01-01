import random
from connect_four import ConnectFour

class AIPlayer:
    def __init__(self, player='O'):
        self.player = player

    def get_move(self, game):
        valid_cols = [c for c in range(game.cols) if game.board[0][c] == ' ']
        if not valid_cols:
            return None
        
        # Check if AI can win in the next move
        for col in valid_cols:
            temp_board = [row[:] for row in game.board]
            temp_game = ConnectFour(game.rows, game.cols)
            temp_game.board = temp_board
            temp_game.current_player = self.player
            if temp_game.drop_disc(col) and temp_game.check_win():
                return col

        # Check if opponent can win in the next move and block them
        opponent = 'X' if self.player == 'O' else 'O'
        for col in valid_cols:
            temp_board = [row[:] for row in game.board]
            temp_game = ConnectFour(game.rows, game.cols)
            temp_game.board = temp_board
            temp_game.current_player = opponent
            if temp_game.drop_disc(col) and temp_game.check_win():
                return col

        # Otherwise, prefer center columns or pick randomly
        center = game.cols // 2
        if center in valid_cols:
            return center
            
        return random.choice(valid_cols)

if __name__ == '__main__':
    game = ConnectFour()
    ai = AIPlayer('O')
    print("Welcome to Connect 4 against AI!")
    while True:
        game.print_board()
        if game.current_player == 'X':
            try:
                col = int(input(f"Player {game.current_player}, choose column (0-{game.cols-1}): "))
            except ValueError:
                print("Invalid input. Please enter an integer.")
                continue
            if not game.drop_disc(col):
                print("Invalid move. Column is either full or out of bounds. Try again.")
                continue
        else:
            col = ai.get_move(game)
            print(f"AI plays in column {col}")
            game.drop_disc(col)

        if game.check_win():
            game.print_board()
            print(f"Player {game.current_player} wins!")
            break

        if game.is_board_full():
            game.print_board()
            print("It's a tie!")
            break

        game.switch_player()
