# Import random module
# This module is used to generate random numbers
import random


# Import required classes and functions from DEAP library
from deap import base       # Contains toolbox and fitness classes
from deap import creator    # Used to create custom classes
from deap import tools      # Contains crossover, mutation, selection tools
from deap import algorithms # Contains evolutionary algorithms


# Create fitness class
# weights=(1.0,) means maximization problem
# Higher fitness value is better
creator.create(
    "FitnessMax",
    base.Fitness,
    weights=(1.0,)
)


# Create Individual class
# Individual is represented as list
# Each individual also contains fitness information
creator.create(
    "Individual",
    list,
    fitness=creator.FitnessMax
)


# Create toolbox object
# Toolbox stores all genetic operators
toolbox = base.Toolbox()


# Register attribute generator
# Generates random binary value 0 or 1
toolbox.register(
    "attr_bool",
    random.randint,
    0,
    1
)


# Register individual creation function
# tools.initRepeat repeats attr_bool 10 times
# Creates individual with 10 binary values
toolbox.register(
    "individual",
    tools.initRepeat,
    creator.Individual,
    toolbox.attr_bool,
    10
)


# Register population creation function
# Creates list of individuals
toolbox.register(
    "population",
    tools.initRepeat,
    list,
    toolbox.individual
)


# Define fitness function
# Fitness is calculated as sum of binary values
# More number of 1s means better fitness
def fitness_function(individual):

    # sum(individual) counts total number of 1s
    # Return value must be tuple
    return (sum(individual),)


# Register fitness evaluation function
toolbox.register(
    "evaluate",
    fitness_function
)


# Register crossover operator
# Two-point crossover exchanges genes between parents
toolbox.register(
    "mate",
    tools.cxTwoPoint
)


# Register mutation operator
# mutFlipBit flips binary bits randomly
# indpb = independent probability for each bit mutation
toolbox.register(
    "mutate",
    tools.mutFlipBit,
    indpb=0.1
)


# Register selection operator
# Tournament selection selects best individuals
# tournsize=3 means 3 individuals compete
toolbox.register(
    "select",
    tools.selTournament,
    tournsize=3
)


# Create initial population
# n=6 means population contains 6 individuals
population = toolbox.population(n=6)


# Define total number of generations
GENERATIONS = 10


# Display initial population
print("INITIAL POPULATION\n")


# Traverse all individuals
for individual in population:

    print(individual)


# Start evolution process
for generation in range(GENERATIONS):

    # Display generation number
    print(f"\nGeneration {generation + 1}")


    # Select individuals from current population
    offspring = toolbox.select(
        population,
        len(population)
    )


    # Clone selected individuals
    # Clone prevents modifying original individuals
    offspring = list(
        map(toolbox.clone, offspring)
    )


    # Apply crossover operation
    # Select pairs of individuals
    for child1, child2 in zip(
        offspring[::2],
        offspring[1::2]
    ):

        # Apply crossover with probability 0.7
        if random.random() < 0.7:

            # Perform crossover
            toolbox.mate(child1, child2)

            # Remove old fitness values
            # Fitness must be recalculated
            del child1.fitness.values
            del child2.fitness.values


    # Apply mutation operation
    for mutant in offspring:

        # Mutation probability 0.2
        if random.random() < 0.2:

            # Perform mutation
            toolbox.mutate(mutant)

            # Delete old fitness value
            del mutant.fitness.values


    # Find individuals with invalid fitness
    # Invalid fitness means fitness needs recalculation
    invalid_individuals = [

        ind for ind in offspring
        if not ind.fitness.valid
    ]


    # Calculate fitness for invalid individuals
    fitnesses = map(
        toolbox.evaluate,
        invalid_individuals
    )


    # Assign calculated fitness values
    for ind, fit in zip(
        invalid_individuals,
        fitnesses
    ):

        ind.fitness.values = fit


    # Replace old population with new population
    population[:] = offspring


    # Display individuals and fitness values
    for individual in population:

        print(
            f"Individual: {individual} "
            f"Fitness: {individual.fitness.values}"
        )


# Select best individual from final population
best_individual = tools.selBest(
    population,
    1
)[0]


# Display best individual
print("\nBEST INDIVIDUAL")


# Display individual
print(best_individual)


# Display fitness value
print("Fitness:", best_individual.fitness.values)


# & C:\Users\Sakshi\.local\bin\python3.14.exe -m pip install deap --break-system-packages
# ModuleNotFoundError: No module named 'deap'

# Explanation:

# This program implements a simple Distributed Evolutionary Algorithm using the DEAP library.

# Working:

# Random population is generated.
# Each individual contains binary values.
# Fitness is calculated using number of 1s.
# Tournament selection chooses best individuals.
# Crossover combines parents.
# Mutation introduces random changes.
# New population is created.
# Process repeats for multiple generations.
# Best individual is selected.

# Concepts used:

# Population
# Fitness evaluation
# Selection
# Crossover
# Mutation
# Evolution

# Applications:

# Optimization problems
# Machine learning
# Scheduling
# Artificial intelligence
# Evolutionary computing


# High-level algorithm for the distributed evolutionary algorithm: 
# 1. Generate an initial population of individuals using random values within the defined search 
# space. 
# 2. Evaluate the fitness of each individual in the population using the objective function. 
# 3. Repeat for a fixed number of generations: 
# a. Select individuals from the population for reproduction based on their fitness. 
# b. Generate offspring by applying crossover and mutation operators on selected 
# individuals. 
# c. Evaluate the fitness of the generated offspring. 
# d. Determine the individuals that will survive to the next generation. This may involve 
# replacing the current population entirely or merging it with the offspring population. 
# e. Check termination conditions. If satisfied, stop the algorithm; otherwise, continue to the 
# next generation. 
# 4. Output the best individual found during the evolutionary process.