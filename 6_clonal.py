import random  # Import random module for generating random values

TARGET = "11110000"  # Define target binary string

POPULATION_SIZE = 6  # Define total number of antibodies in population

GENERATIONS = 20  # Define total number of generations

MUTATION_RATE = 0.1  # Define mutation probability


def create_antibody(length):  # Function to create random antibody

    antibody = ""  # Initialize empty antibody string

    for i in range(length):  # Loop through required length

        antibody += random.choice(["0", "1"])  # Add random binary bit

    return antibody  # Return generated antibody


def fitness_function(antibody):  # Function to calculate fitness

    score = 0  # Initialize fitness score

    for i in range(len(TARGET)):  # Traverse all bits

        if antibody[i] == TARGET[i]:  # Check if bits match

            score += 1  # Increase score if bits match

    return score  # Return final fitness score


def clone_antibody(antibody, num_clones):  # Function to clone antibody

    clones = []  # Create empty clone list

    for i in range(num_clones):  # Generate required clones

        clones.append(antibody)  # Add antibody clone

    return clones  # Return clones


def mutate_antibody(antibody):  # Function to mutate antibody

    mutated = ""  # Initialize mutated antibody string

    for bit in antibody:  # Traverse each bit

        if random.random() < MUTATION_RATE:  # Check mutation condition

            if bit == "0":  # If bit is 0

                mutated += "1"  # Flip to 1

            else:  # Otherwise

                mutated += "0"  # Flip to 0

        else:  # If mutation does not occur

            mutated += bit  # Keep original bit

    return mutated  # Return mutated antibody


population = []  # Create empty population list


for i in range(POPULATION_SIZE):  # Generate initial population

    antibody = create_antibody(len(TARGET))  # Create random antibody

    population.append(antibody)  # Add antibody to population


for generation in range(GENERATIONS):  # Start generations loop

    print(f"\nGeneration {generation + 1}")  # Display generation number

    fitness_scores = []  # Create empty fitness list


    for antibody in population:  # Traverse population

        fitness = fitness_function(antibody)  # Calculate fitness

        fitness_scores.append((fitness, antibody))  # Store fitness and antibody

        print(f"Antibody: {antibody} -> Fitness: {fitness}")  # Display antibody info


    fitness_scores.sort(reverse=True)  # Sort antibodies by fitness


    best_antibodies = fitness_scores[:2]  # Select best 2 antibodies


    print("\nBest Antibodies:")  # Display heading


    for item in best_antibodies:  # Traverse best antibodies

        print(item)  # Display best antibody


    new_population = []  # Create new population list


    for fitness, antibody in best_antibodies:  # Traverse selected antibodies

        num_clones = fitness  # Set clone count equal to fitness


        clones = clone_antibody(antibody, num_clones)  # Generate clones


        for clone in clones:  # Traverse clones

            mutated_clone = mutate_antibody(clone)  # Mutate clone

            new_population.append(mutated_clone)  # Add mutated clone


    while len(new_population) < POPULATION_SIZE:  # Fill remaining population

        random_antibody = create_antibody(len(TARGET))  # Generate random antibody

        new_population.append(random_antibody)  # Add random antibody


    population = new_population[:POPULATION_SIZE]  # Update population


print("\nFinal Population")  # Display final population heading


for antibody in population:  # Traverse final population

    fitness = fitness_function(antibody)  # Calculate fitness

    print(f"Antibody: {antibody} -> Fitness: {fitness}")  # Display final result


# Explanation:

# This program implements the Clonal Selection Algorithm inspired by the biological immune system.

# Working:

# Random antibodies are generated.
# Fitness is calculated by comparing antibodies with target string.
# Best antibodies are selected.
# Selected antibodies create clones.
# Clones undergo mutation.
# New population is formed.
# Process repeats for multiple generations.

# Concepts used:

# Antibody → candidate solution
# Fitness → quality of solution
# Cloning → reproduction of best solutions
# Mutation → random variation

# Applications:

# Optimization problems
# Pattern recognition
# Artificial immune systems
# Machine learning
# Data mining


# Clonal Selection Algorithm (CSA): 
# 1. Start by generating an initial population of candidate solutions (antibodies) randomly or using a 
# heuristic method. 
# 2. Evaluate the fitness of each candidate solution using the objective function, determining how 
# well it performs in solving the optimization problem. 
# 3. Select a proportion of the fittest candidate solutions based on their fitness scores to undergo 
# cloning. The number of clones generated for each selected solution is proportional to its fitness. 
# 4. Introduce diversity into the population by applying mutation or hypermutation to the cloned 
# candidate solutions. This involves randomly modifying the cloned solutions to explore new 
# regions of the search space. 
# 5. Evaluate the fitness of the mutated candidate solutions. 
# 6. Select candidate solutions for the next generation population based on their fitness, considering 
# both the original candidate solutions and their mutated clones. 
# 7. Repeat steps 3-6 for a predefined number of generations or until a termination criterion is met 
# (e.g., a satisfactory solution is found, or a maximum number of iterations is reached). 
# 8. Return the best candidate solution found during the optimization process as the solution to the 
# optimization problem. 