import random
from Vars import *
import time
# genetic algorithm functions
def generate_board():
    # Random initial state
    start_state = [random.randint(0, n - 1) for _ in range(n)]
    return start_state

def create_initial_population( population_size):
    return [generate_board() for _ in range(population_size)]


def fitness(state):
    # Calculate fitness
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

    return MAX_FITNESS - conflicts

def roulette_wheel(population, fitness_values):
    # Roulette wheel selection
    total_fitness = sum(fitness_values)
    probabilities = [f / total_fitness for f in fitness_values]
    return random.choices(population, weights=probabilities, k=1)[0]

def crossover(parent1, parent2,crossover_method):
    if crossover_method:
        # one point crossover
        return parent1[:n//2] + parent2[n//2:]
    else :
        # uniform crossover
        child = parent1[:]
        for i in range(1,n,2):
            child[i] = parent2[i]
        return child

def mutate(state,p0):
    for i in range(n):
        if random.random() < p0:
            rand = random.randint(0,n-1)
            state[i] = rand if rand not in state else state[i]
    return state

def genetic_algorithm_test(population_size=200 , p0 = 0.1, gmax = 1000,crossover_method=True):
    population = create_initial_population(population_size)
    fitness_values = [fitness(state) for state in population]
    g = 0
    while g < gmax :
        if max(fitness_values) == n * (n - 1) // 2:
            break
        new_population = []
        for _ in range(population_size):
            for _ in range(n//2):
                parent1 = list(roulette_wheel(population, fitness_values))
                parent2 = list(roulette_wheel(population, fitness_values))
                while parent1 == parent2:
                    parent2 = list(roulette_wheel(population, fitness_values))

                child = crossover(parent1, parent2,crossover_method)
                child = mutate(child,p0)
                child1 = child[n//2:] + child[:n//2]
                child1 = mutate(child1,p0)
                new_population.append(child)
                new_population.append(child1)
                if len(new_population) >= population_size:
                    new_population = new_population[:population_size]
                    break
        population = new_population
        fitness_values = [fitness(state) for state in population]
        g += 1

    return max(fitness_values)

def genetic_algorithm(population_size=200 , p0 = 0.09, gmax = 1000,crossover_method = True):

    start_time = time.time()
    population = create_initial_population(population_size)
    fitness_values = [fitness(state) for state in population]
    g = 0
    sol = False
    while g < gmax and time.time() - start_time < max_time:
        if max(fitness_values) == MAX_FITNESS:
            sol = True
            output.write("Solution found!\n")
            break
        output.write(f'generation = {g}\n')
        output.write('===================\n')
        new_population = []
        for i in range(population_size):
            parent1 = list(roulette_wheel(population, fitness_values))
            parent2 = list(roulette_wheel(population, fitness_values))
            while parent1 == parent2:
                parent2 = list(roulette_wheel(population, fitness_values))
            child = crossover(parent1, parent2,crossover_method)
            child = mutate(child,p0)
            output.write(f'{child}\n')
            new_population.append(child)
        population = new_population
        fitness_values = [fitness(state) for state in population]
        g += 1

    if not sol:
        if g >= gmax:
            output.write("No solution found within the number of generations!.\n")
        elif time.time() - start_time > max_time:
            output.write('No solution found within the time limit.\n')
    output.write('time taken :' + str(time.time() - start_time) + '\n')
    solution_index = fitness_values.index(max(fitness_values))
    best_solution = list(population[solution_index])
    output.write(f"Best solution = {best_solution}\n")
    output.write(f'best solution performance {(max(fitness_values)*100/MAX_FITNESS)}%\n')
    return best_solution
