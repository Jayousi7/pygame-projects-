import pygame
import random
import heapq
import time
pygame.init()

# Colors
WHITE = (255, 190, 90)   
BLACK = (250, 130, 70)   
# vars and Size of the board
max_time = 60 * 10
SCREEN_SIZE = 720
n = 90
cell_size = SCREEN_SIZE // n
# Create a window
screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))
pygame.display.set_caption("N-Queens ")
# queen picture 
queen_pic = pygame.transform.scale(pygame.image.load("queen.png").convert_alpha(), (cell_size, cell_size))

def draw_board(state):
    screen.fill(WHITE)
    # Draw the chessboard
    for row in range(n):
        for col in range(n):
            color = BLACK if (row + col) % 2 == 0 else WHITE
            pygame.draw.rect(screen, color, (col * cell_size, row * cell_size, cell_size, cell_size))

    # Check for attacking queens
    attacked_positions = set()

    columns = set()
    diag_left = set()  # Tracks diagonals where row - col is the same
    diag_right = set()  # Tracks diagonals where row + col is the same

    for row in range(n):
        col = state[row]
        if col in columns or (row - col) in diag_left or (row + col) in diag_right:
            # Record the attacked position
            attacked_positions.add((row, col))
        # Add the current queen's position to the trackers
        columns.add(col)
        diag_left.add(row - col)
        diag_right.add(row + col)

    # Highlight attacked queens
    for row, col in attacked_positions:
        pygame.draw.rect(screen, (255, 0, 0, 100), (col * cell_size, row * cell_size, cell_size, cell_size))

    # Draw the queens
    for row in range(n):
        queen_col = state[row]
        screen.blit(queen_pic, (queen_col * cell_size, row * cell_size))

    pygame.display.flip()

def heuristic(state):
    """Combinatorial heuristic: Count pairs of conflicting queens."""
    conflicts = 0
    col_count = [0] * n
    diag_left_count = [0] * (2 * n - 1)
    diag_right_count = [0] * (2 * n - 1)

    for row in range(n):
        col = state[row]
        col_count[col] += 1
        diag_left_count[row - col + (n - 1)] += 1
        diag_right_count[row + col] += 1

    # Calculate conflicts using combinatorics: C(n, 2) = n * (n - 1) / 2
    for count in col_count:
        if count > 1:
            conflicts += count * (count - 1) // 2
    for count in diag_left_count:
        if count > 1:
            conflicts += count * (count - 1) // 2
    for count in diag_right_count:
        if count > 1:
            conflicts += count * (count - 1) // 2

    return conflicts 

def get_neighbors(state):

    neighbors = []
    columns = set(state)  # Columns where queens are already placed
    diag_left = {row - col for row, col in enumerate(state)}  # Left diagonals
    diag_right = {row + col for row, col in enumerate(state)}  # Right diagonals

    for row in range(n):
        for col in range(n):

            if col == state[row]:  # Skip if the queen is already in this column
                continue

            # Check if the position (row, col) is safe
            if col not in columns and (row - col) not in diag_left and (row + col) not in diag_right:
                # Create a new state with the queen moved to (row, col)
                new_state = list(state)
                new_state[row] = col
                neighbors.append(tuple(new_state))

    return neighbors

def a_star():
    start_time = time.time() # start the timer to handel time limit
    
    start_state = tuple([random.randint(0, n - 1) for _ in range(n)]) # Random initial state

    #==========================
    draw_board(start_state)
    #==========================

    open_list = []
    heapq.heappush(open_list, (0, start_state))  # Push initial state with  heuristic = 0 (will be updated in the loop)
    g_cost = {start_state: 0}  # g_cost = number of steps from start state 

    closed_list = set() # Set to store visited states and to avoid infinite loop 

    while open_list:
        _, current = heapq.heappop(open_list)

        # If solution found (no conflicts)
        hc = heuristic(current)
        pygame.display.set_caption(f"N-Queens: Current Heuristic = {hc}, Steps = {g_cost[current]}")

        if hc == 0:
            return current

        #=======================
        #draw_board(current)
        #=======================
        closed_list.add(current)
        
        # Generate neighbors and evaluate them
        for neighbor in get_neighbors(current):
            if neighbor in closed_list:
                continue
            g = g_cost[current] + 1  # Increment the cost of moving to this state
            h = heuristic(neighbor)  # Calculate conflicts
            w = ( 1 + h // (g + 1))*2
            if neighbor not in g_cost or g_cost[neighbor] > g+w*h :
                g_cost[neighbor] = g
                f = g + w*h  # total cost
                heapq.heappush(open_list, (f, neighbor))
        # time limit handel 
        if time.time() - start_time > max_time:
            print("Time limit exceeded")
            return current 

    return []



start = time.time()
solution = a_star()
end = time.time()
total_time = end - start
# Print and draw the final solution 
print("Final Solution:", solution)
print("Time:", total_time )
draw_board(solution)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()  
            