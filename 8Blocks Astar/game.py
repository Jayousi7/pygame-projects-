import pygame
import random
import heapq
import time

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 460, 550
CELL_SIZE = WIDTH //3
states_file = open("states.txt", "w")
# Colors
BACKGROUND_COLOR = (255, 190, 90)  
BLOCK_COLOR = (250, 130, 70) 
GRID_COLOR = (74, 74, 74)  
TEXT_COLOR = (0, 0, 0)  
CLICKED_COLOR = (255, 154, 0)
CLICKED_TEXT_COLOR = (60,60,60)

# Font
FONT = pygame.font.Font(None, 30)
BUTTON_FONT = pygame.font.Font(None, 30)
COUNTER_FONT = pygame.font.Font(None, 25)

# Initialize the grid (3x3 with numbers 1-8, empty cell is 0)
grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

# Empty cell position
empty_cell = (2, 2)  # Row, Column

# Move counter and timer
move_counter = 0
start_time = time.time()
max_time = 1
end_time = time.time()

def draw_grid():
    """Draw the 3x3 grid with numbers."""
    screen.fill(BACKGROUND_COLOR)

    for row in range(3):
        for col in range(3):
            x, y = col * CELL_SIZE, row * CELL_SIZE + 90
            if grid[row][col] != 0:
                pygame.draw.rect(screen, BLOCK_COLOR, (x + 5, y + 5, CELL_SIZE - 10 , CELL_SIZE - 10 ), border_radius=10)
                text = FONT.render(str(grid[row][col]), True, TEXT_COLOR)
                text_rect = text.get_rect(center=(x + CELL_SIZE // 2, y + CELL_SIZE // 2 ))
                screen.blit(text, text_rect)
                pygame.draw.rect(screen, GRID_COLOR, (x+5, y+5, CELL_SIZE-10, CELL_SIZE-10), 3, border_radius = 10)

def shuffle_grid():
    """Shuffle the grid while ensuring solvability."""
    global grid, empty_cell
    flat_grid = [num for row in grid for num in row]
    random.shuffle(flat_grid)
    grid = [flat_grid[i:i + 3] for i in range(0, len(flat_grid), 3)]
    empty_cell = [(row, col) for row in range(3) for col in range(3) if grid[row][col] == 0][0]
    
def is_solved():
    flat_grid = [num for row in grid for num in row]
    return flat_grid == [1, 2, 3, 4, 5, 6, 7, 8, 0]

def a_star_search(start):
    
    def heuristic(state):
        # Calculate the Manhattan distance as the heuristic
        distance = 0
        for i in range(3):
            for j in range(3):
                if state[i][j] != 0:
                    target_row = (state[i][j] - 1) // 3 # calculates the row of the target number
                    target_col = (state[i][j] - 1) % 3  # calculates the column of the target number 
                    
                    distance += abs(i - target_row) + abs(j - target_col) #+ state[i][j] != goal[i][j]
                
                
                    
        return distance
    
    def get_neighbors(state):
        # Get valid neighboring states.
        neighbors = []
        empty_row, empty_col = [(r, c) for r in range(3) for c in range(3) if state[r][c] == 0][0]
        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in moves:
            new_row, new_col = empty_row + dr, empty_col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_state = [row[:] for row in state]
                new_state[empty_row][empty_col], new_state[new_row][new_col] = new_state[new_row][new_col], new_state[empty_row][empty_col]
                neighbors.append(new_state)
        return neighbors

    start_tuple = tuple(tuple(row) for row in start)
    goal = tuple(tuple(row) for row in [[1, 2, 3], [4, 5, 6], [7, 8, 0]])

    open_set = []
    # heap q is priority queue where first element has lowest the heuristic value 
    # in this case the element we are appindg has the lowest heuristic value 
    # and it represents the best next state to expand
    heapq.heappush(open_set, (heuristic(start), 0, start_tuple, []))
    visited = set()
    states_file = open("states.txt", "w")
    while open_set:
        curr_cost, cost, current, path = heapq.heappop(open_set) 
        # ignore the first element heuristic value(curr_cost) its not needed anymore 
        # it was used to sort the queue to decide the next state to expand
        if current in visited:
            continue
        visited.add(current)
        currlist = list(current)
        states_file.write(f"current state\n{currlist[0]}\n{currlist[1]}\n{currlist[2]}\n")
        #states_file.write("heuristic value: " + str(curr_cost)+"\n")
        states_file.write("=======================\n")
        if current == goal:

            return path

        for neighbor in get_neighbors([list(row) for row in current]):
            f = heuristic(neighbor)+cost+1
            neighbor_tuple = tuple(tuple(row) for row in neighbor)
            if neighbor_tuple not in visited:
                states_file.write( f"{neighbor[0]}\n{neighbor[1]}\n{neighbor[2]}\n") 
                states_file.write("heuristic value: " + str(f) + "                             \n")
                heapq.heappush(open_set, (cost + f + 1, cost + 1, neighbor_tuple, path + [neighbor]))
        states_file.write(f"level {cost+1}\n")
        states_file.write("=======================\n")
        end_time = time.time()
        if (end_time-start_time) > max_time:
            return []
        
    #all state nods are visited , no solution found
    return []


# Pygame setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("8 Puzzle Solver")

shuffle_grid()
solution = []

running = True
clock = pygame.time.Clock()
solution_index = 0
is_solving = False
time_taken = 0
while running:
    screen.fill(BACKGROUND_COLOR)
    draw_grid()

    # Solve button
    pygame.draw.rect(screen, BLOCK_COLOR, (20,20,60,50), border_radius=10)
    pygame.draw.rect(screen, GRID_COLOR, (20,20,60,50), 3, border_radius=10)
    text = BUTTON_FONT.render("Solve", True, TEXT_COLOR)
    text_rect = text.get_rect(center=(50, 45))
    screen.blit(text, text_rect) 
 
    # Reset button
    pygame.draw.rect(screen, BLOCK_COLOR, (WIDTH-80,20,60,50), border_radius=10)
    pygame.draw.rect(screen, GRID_COLOR, (WIDTH-80, 20, 60, 50), 3, border_radius=10)
    text = BUTTON_FONT.render("Reset", True, TEXT_COLOR)
    text_rect = text.get_rect(center=(WIDTH-50, 45))
    screen.blit(text, text_rect)

    # Moves counter
    counter_text = COUNTER_FONT.render(f"Moves: {move_counter}", True, TEXT_COLOR)
    counter_rect = counter_text.get_rect(center=(WIDTH // 2 , 30))
    screen.blit(counter_text, counter_rect)

   
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            states_file = open('states.txt', 'w')
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            if 20 <= x and x <= 80 and 20 <= y <= 70 and ( is_solving == False ) :  # Solve button clicked
                is_solving = True
                
                
                pygame.draw.rect(screen, CLICKED_COLOR, (20, 20, 60, 50), border_radius=10)
                pygame.draw.rect(screen, GRID_COLOR, (20, 20, 60, 50), 4, border_radius=10)
                text = BUTTON_FONT.render("Solve", True, CLICKED_TEXT_COLOR)
                text_rect = text.get_rect(center=(50, 45))
                screen.blit(text, text_rect) 
                start_time = time.time()
                solution = a_star_search(grid)
                time_taken = end_time-start_time

                solution_index = 0
                move_counter = 0
                end_time = time.time()
                time_taken = end_time - start_time
            elif WIDTH-80 <= x and x <= WIDTH-20 and 20 <= y <= 70:  # Reset button clicked
                states_file=open("states.txt", "w")
                time_taken = 0
                is_solving = False
                pygame.draw.rect(screen, CLICKED_COLOR, (WIDTH-80,20,60,50), border_radius=10)
                pygame.draw.rect(screen, GRID_COLOR, (WIDTH-80, 20, 60, 50), 4, border_radius=10)
                text = BUTTON_FONT.render("Reset", True, CLICKED_TEXT_COLOR)
                text_rect = text.get_rect(center=(WIDTH-50, 45))
                screen.blit(text, text_rect)
                shuffle_grid()
                move_counter = 0
                solution = []
                solution_index = 0
            
    # Timer
    
    if time_taken <= max_time :
        if is_solved() :
            timer_text = COUNTER_FONT.render(f"A* solved in {round(time_taken,12)}s" , True, TEXT_COLOR)
            timer_rect = timer_text.get_rect(center=(WIDTH // 2 , 60))
            screen.blit(timer_text, timer_rect)
        if not is_solved() and time_taken > 0 and  solution_index < len(solution) :
            timer_text2 = COUNTER_FONT.render(f"A* is calculating the solution" , True, TEXT_COLOR)
            timer_rect2 = timer_text2.get_rect(center=(WIDTH // 2, 60))
            screen.blit(timer_text2, timer_rect2)
       
        
    else :
        timer_text2 = COUNTER_FONT.render(f"this state is unsolvable please reset" , True, TEXT_COLOR)
        timer_rect2 = timer_text2.get_rect(center=(WIDTH // 2, 60))
        screen.blit(timer_text2, timer_rect2)
    
    
    # Show solution steps
    if solution_index < len(solution) :
        grid = [list(row) for row in solution[solution_index]]
        
       
        solution_index += 1
        move_counter += 1
        pygame.time.wait(200)

    pygame.display.flip()
    clock.tick(10)
   

pygame.quit()
