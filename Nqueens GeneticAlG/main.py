import pygame
from GAmethods import genetic_algorithm
from Vars import *

sol = []
if optimize:
    from Bayesian_optimizer import best_param
# calculating the best parameters using Bayesian optimizer
#=============================================================================
    popSize = best_param.x[0]
    pNote = best_param.x[1]
    Gmax = best_param.x[2]
    cross_method = best_param.x[3]
    sol = genetic_algorithm(population_size=popSize, p0=pNote, gmax=Gmax,crossover_method=cross_method)
    perform = '{:.0%}'.format(-best_param.fun/MAX_FITNESS)
    output.write(f"Best parameters found: Population size={popSize}, p0={pNote}, "f" Gmax={Gmax} ")
    output.write(f" cross method = {'onepoint' if cross_method else 'uniform'}  with performance: {perform}")
#===================================================================================
else :
    popSize = 2000
    pNote = 0.014137393017944514
    Gmax = 600
    cross_method = True# true for one point false for uniform
    sol = genetic_algorithm(population_size=popSize, p0=pNote, gmax=Gmax,crossover_method=cross_method)
# solution representation using pygame
# vars
SCREEN_SIZE = 720
cell_size = SCREEN_SIZE // n
# Colors
WHITE = (255, 190, 90)
BLACK = (250, 130, 70)
# screen and caption setup
screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))
pygame.display.set_caption("N-Queens using Genetic Algorithm")
# queen picture
queen_pic = pygame.transform.scale(pygame.image.load("queen.png").convert_alpha(), (cell_size, cell_size))
# draw function
def draw_board(state):
    screen.fill(WHITE)

    # Draw the chessboard
    for row in range(n):
        for col in range(n):
            color = BLACK if (row + col) % 2 == 0 else WHITE
            pygame.draw.rect(screen, color, (col * cell_size, row * cell_size, cell_size, cell_size))

    # Check for attacking queens
    attacked_positions = set()

    columns = list()
    diag_left = list()  # Tracks diagonals where row - col is the same
    diag_right = list()  # Tracks diagonals where row + col is the same

    for row in range(n):
        col = state[row]
        # Add the current queen's position to the trackers
        columns.append(col)
        diag_left.append(row - col)
        diag_right.append(row + col)
    for row in range(n):
        col = state[row]
        if columns.count(col)>1 or diag_left.count(row - col)>1 or diag_right.count(row + col)>1  :
            # Record the attacked position
            attacked_positions.add((row, col))


    # Highlight attacked queens
    for row, col in attacked_positions:
        pygame.draw.rect(screen, (255, 0, 0, 100), (col * cell_size, row * cell_size, cell_size, cell_size))

    # Draw the queens
    for row in range(n):
        queen_col = state[row]
        screen.blit(queen_pic, (queen_col * cell_size, row * cell_size))

    pygame.display.flip()

draw_board(sol)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
