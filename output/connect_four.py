import sys

class ConnectFour:
    def __init__(self, rows=6, cols=7):
        self.rows = rows
        self.cols = cols
        self.board = [[' ' for _ in range(cols)] for _ in range(rows)]
        self.current_player = 'X'

    def print_board(self):
        print()
        for row in self.board:
            print('|' + '|'.join(row) + '|')
        print('-' * (self.cols * 2 + 1))
        print(' ' + ' '.join(str(i) for i in range(self.cols)))
        print()

    def drop_disc(self, col):
        if col < 0 or col >= self.cols:
            return False
        for row in range(self.rows - 1, -1, -1):
            if self.board[row][col] == ' ':
                self.board[row][col] = self.current_player
                return True
        return False

    def check_win(self):
        # Check horizontal
        for r in range(self.rows):
            for c in range(self.cols - 3):
                if self.board[r][c] == self.current_player and \
                   self.board[r][c+1] == self.current_player and \
                   self.board[r][c+2] == self.current_player and \
                   self.board[r][c+3] == self.current_player:
                    return True

        # Check vertical
        for r in range(self.rows - 3):
            for c in range(self.cols):
                if self.board[r][c] == self.current_player and \
                   self.board[r+1][c] == self.current_player and \
                   self.board[r+2][c] == self.current_player and \
                   self.board[r+3][c] == self.current_player:
                    return True

        # Check positively sloped diagonals
        for r in range(3, self.rows):
            for c in range(self.cols - 3):
                if self.board[r][c] == self.current_player and \
                   self.board[r-1][c+1] == self.current_player and \
                   self.board[r-2][c+2] == self.current_player and \
                   self.board[r-3][c+3] == self.current_player:
                    return True

        # Check negatively sloped diagonals
        for r in range(self.rows - 3):
            for c in range(self.cols - 3):
                if self.board[r][c] == self.current_player and \
                   self.board[r+1][c+1] == self.current_player and \
                   self.board[r+2][c+2] == self.current_player and \
                   self.board[r+3][c+3] == self.current_player:
                    return True

        return False

    def is_board_full(self):
        return all(self.board[0][c] != ' ' for c in range(self.cols))

    def switch_player(self):
        self.current_player = 'O' if self.current_player == 'X' else 'X'

    def play(self):
        print("Welcome to Connect 4!")
        print("Player X vs Player O")
        while True:
            self.print_board()
            try:
                col = int(input(f"Player {self.current_player}, choose column (0-{self.cols-1}): "))
            except ValueError:
                print("Invalid input. Please enter an integer.")
                continue

            if not self.drop_disc(col):
                print("Invalid move. Column is either full or out of bounds. Try again.")
                continue

            if self.check_win():
                self.print_board()
                print(f"Player {self.current_player} wins!")
                break

            if self.is_board_full():
                self.print_board()
                print("It's a tie!")
                break

            self.switch_player()

if __name__ == "__main__":
    game = ConnectFour()
    game.play()
