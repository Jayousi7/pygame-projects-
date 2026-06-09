import pygame as pg
import numpy as np
import sys
pg.init()

# constants

WIDTH = 600
HEIGHT = 600
LINE_WIDTH = 5
BOARD_ROWS = 3
BOARD_COLS = 3
SQUARE = WIDTH // 3
FONT = pg.font.SysFont("comicsans", 80)
# colors
BLACK = (0, 0, 0)
ORANGE = (255, 190, 90)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
GRAY = (180, 180, 180)
# screen settings
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Tic Tac Toe")
screen.fill(ORANGE)
# board
board = np.zeros((BOARD_ROWS, BOARD_COLS))
# draw methods
def draw_lines(color = BLACK):
    for i in range(1,BOARD_ROWS):
        pg.draw.line(screen, color, (0, SQUARE * i), (WIDTH, SQUARE*i ),LINE_WIDTH)
        pg.draw.line(screen, color, (SQUARE * i,0), ( SQUARE*i,HEIGHT),LINE_WIDTH)
def draw_figures(color=BLACK):
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 1:
                # Draw an "X" for player 1
                text = FONT.render("X", True, color)
                screen.blit(text, (col * SQUARE + SQUARE // 4, row * SQUARE + SQUARE // 4))
            elif board[row][col] == 2:
                # Draw an "O" for player 2
                text = FONT.render("O", True, color)
                screen.blit(text, (col * SQUARE + SQUARE // 4, row * SQUARE + SQUARE // 4))

def mark_square(row,col,player):
    board[row][col] = player

def available_square(row,col):
    return board[row][col] == 0

def is_board_full(check_board=board):
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if check_board[row][col] == 0:
                return False
    return True

def check_win(player, check_board):
    for row in range(BOARD_ROWS):
        if check_board[row][0] == player and check_board[row][1] == player and check_board[row][2] == player:
            return True
    for col in range(BOARD_COLS):
        if check_board[0][col] == player and check_board[1][col] == player and check_board[2][col] == player:
            return True
    if check_board[0][0] == player and check_board[1][1] == player and check_board[2][2] == player:
        return True
    if check_board[0][2] == player and check_board[1][1] == player and check_board[2][0] == player:
        return True

    return False

# main ai algorithem (minmax)
def minmax(minimax_board,depth, ismaximizing,alpha,beta,max_depth):
    if check_win(2,minimax_board):
        return 1
    elif check_win(1,minimax_board):
        return -1
    elif is_board_full() or depth == max_depth:
        return 0
    if ismaximizing:
       best_score = -float('inf')
       for row in range(BOARD_ROWS):
           for col in range(BOARD_COLS):
               if minimax_board[row][col] == 0:
                   minimax_board[row][col] = 2
                   score = minmax(minimax_board,depth+1,False,alpha,beta,max_depth)
                   minimax_board[row][col] = 0
                   best_score = max(score,best_score)
                   alpha = max(alpha,best_score)
                   if beta <= alpha:
                       break
       return best_score
    else :
        best_score = float('inf')
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if minimax_board[row][col] == 0:
                    minimax_board[row][col] = 1
                    score = minmax(minimax_board, depth + 1, True, alpha, beta,max_depth)
                    minimax_board[row][col] = 0
                    best_score = min(score, best_score)
                    beta = min(beta, best_score)
                    if beta <= alpha:
                        break
        return best_score

def best_move(max_depth=10000):
    best_score = -float('inf')
    move = (-1,-1)
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 0:
                board[row][col] = 2
                score = minmax(board,0,False,float('-inf'),float('inf'),max_depth)
                board[row][col] = 0
                if score > best_score:
                    best_score = score
                    move = (row,col)
    if move != (-1,-1):
        mark_square(move[0],move[1],2)
        return True
    return False

def restart():
    screen.fill(ORANGE)
    draw_lines()
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            board[row][col] = 0
draw_lines()
player = 1
game_over = False
while True :
    for event in pg.event.get():
        if event.type == pg.QUIT:
            sys.exit()
        if event.type == pg.MOUSEBUTTONDOWN and not game_over :
            mouse_x, mouse_y = event.pos
            row = mouse_y // SQUARE
            col = mouse_x // SQUARE
            if available_square(row, col):
                mark_square(row, col, player)
                if check_win(1, board):  # Check if player wins
                    game_over = True  # Game over if player wins

                player = player % 2 + 1
                if not game_over:
                    if best_move(10):# AI's move ( difficulty level (easy,normal,hard )=(2,4,6)
                        if check_win(2, board):  # Check if AI wins
                            game_over = True
                    player = player % 2 + 1

                    if is_board_full():  # Check if board is full
                        game_over = True

        if event.type == pg.KEYDOWN:
            if event.key == pg.K_r:
                restart()
                game_over = False
                player = 1

    if not game_over:
        draw_figures()
    else:
        if check_win(1, board):
            draw_figures(GREEN)
            draw_lines(GREEN)
        elif check_win(2, board):
            draw_figures(RED)
            draw_lines(RED)
        elif is_board_full():
            draw_figures(GRAY)
            draw_lines(GRAY)
    pg.display.update()
