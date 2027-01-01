import pygame
import sys
from connect_four import ConnectFour
from connect_four_ai import AIPlayer

# Initialize Pygame
pygame.init()

# Constants
WIDTH = 700
HEIGHT = 600
SQUARESIZE = 100
RADIUS = int(SQUARESIZE / 2 - 5)

BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)

size = (WIDTH, HEIGHT + 100)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("Connect Four vs AI")

font = pygame.font.SysFont("monospace", 35)

def draw_board(game):
    # Draw blue board background with holes
    for c in range(game.cols):
        for r in range(game.rows):
            pygame.draw.rect(screen, BLUE, (c * SQUARESIZE, (r + 1) * SQUARESIZE, SQUARESIZE, SQUARESIZE))
            pygame.draw.circle(screen, BLACK, (int(c * SQUARESIZE + SQUARESIZE / 2), int((r + 1) * SQUARESIZE + SQUARESIZE / 2)), RADIUS)

    # Draw chips
    for c in range(game.cols):
        for r in range(game.rows):
            if game.board[r][c] == 'X':
                pygame.draw.circle(screen, RED, (int(c * SQUARESIZE + SQUARESIZE / 2), int((r + 1) * SQUARESIZE + SQUARESIZE / 2)), RADIUS)
            elif game.board[r][c] == 'O':
                pygame.draw.circle(screen, YELLOW, (int(c * SQUARESIZE + SQUARESIZE / 2), int((r + 1) * SQUARESIZE + SQUARESIZE / 2)), RADIUS)
    pygame.display.update()

def main():
    game = ConnectFour()
    ai = AIPlayer('O')
    game_over = False

    screen.fill(BLACK)
    draw_board(game)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEMOTION and not game_over and game.current_player == 'X':
                pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, SQUARESIZE))
                posx = event.pos[0]
                pygame.draw.circle(screen, RED, (posx, int(SQUARESIZE / 2)), RADIUS)
                pygame.display.update()

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over and game.current_player == 'X':
                pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, SQUARESIZE))
                posx = event.pos[0]
                col = int(posx // SQUARESIZE)

                if game.drop_disc(col):
                    if game.check_win():
                        label = font.render("Player X wins!", 1, RED)
                        screen.blit(label, (40, 10))
                        game_over = True
                    elif game.is_board_full():
                        label = font.render("It's a tie!", 1, WHITE)
                        screen.blit(label, (40, 10))
                        game_over = True
                    else:
                        game.switch_player()
                    
                    draw_board(game)

        # AI turn
        if not game_over and game.current_player == 'O':
            pygame.time.wait(500) # Small delay for realistic AI thinking
            col = ai.get_move(game)
            if col is not None and game.drop_disc(col):
                if game.check_win():
                    label = font.render("AI (Player O) wins!", 1, YELLOW)
                    screen.blit(label, (40, 10))
                    game_over = True
                elif game.is_board_full():
                    label = font.render("It's a tie!", 1, WHITE)
                    screen.blit(label, (40, 10))
                    game_over = True
                else:
                    game.switch_player()

                draw_board(game)

        if game_over:
            pygame.time.wait(3000)
            game = ConnectFour()
            game_over = False
            screen.fill(BLACK)
            draw_board(game)

if __name__ == '__main__':
    main()
