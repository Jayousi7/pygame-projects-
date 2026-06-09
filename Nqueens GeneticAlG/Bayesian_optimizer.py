from GAmethods import genetic_algorithm_test
from skopt import gp_minimize
from skopt.space import Integer, Real

# Bayesian Optimization
param_space = [
    Integer(100, 1000, name='population_size'),  # range of population size
    Real(0.01, 0.1, name='p0'),  # range of mutation rate
    Integer(1000, 20000, name='Gmax'),  # range of number of generations
    Integer(0,1,name ='crossover method') # crossover method onepoint/uniform
]

def objective_function(params):
    population_size, p0_test, gmax_test ,crossover_method= params
    # Run GA with the current set of parameters and return negative performance to minimize
    performance = genetic_algorithm_test(population_size, p0_test,  gmax_test,crossover_method)
    return -performance
best_param =  gp_minimize(objective_function, param_space, n_calls=10, random_state=50,kappa=2.1,n_jobs=-1 )