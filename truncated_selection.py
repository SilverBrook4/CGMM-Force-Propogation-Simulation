import numpy as np
import os
import uuid
import copy
import constants as c
from solution import Solution

class TruncatedSelection:

    # TODO: init the evo algorithm, create intitial parents, set up ID (uuid) for work across cores
    def __init__(self, test="test", num_test=0, use_mutation=True, use_crossover=True, num_generations=c.NUM_GENERATIONS, num_parents=c.POPULATION_SIZE):

        self.name = test + str(num_test)

        self.num_generations = num_generations
        self.num_parents = num_parents
        self.use_mutation = use_mutation
        self.use_crossover = use_crossover

        self.parents = {}
        self.children = {}

        x = np.random.uniform(c.TARGET_X_MIN, c.TARGET_X_MAX)
        y = np.random.uniform(c.TARGET_Y_MIN, c.TARGET_Y_MAX)

        self.target = [x, y]

        # create starting parents
        for parent in range(self.num_parents):

            self.parents[parent] = Solution(uuid.uuid4().hex, self.target)

        self.fitness_over_time = np.zeros(num_generations)
        self.diversity_over_time = np.zeros(num_generations)
        self.diversity_per_gene_over_time = np.zeros((num_generations, 4))


    '''
    Evolves the population over all generations
    '''
    def evolve(self):

        self.evaluate(self.parents)

        for generation in range(self.num_generations):

            if c.PRINT_SEARCH_DATA: print(f"Generation: {generation}")

            self.evolve_one_generation(generation)


    '''
    Processes one generation of mutation, evaluation, and selection
    '''
    def evolve_one_generation(self, generation):

        self.spawn_children()
        if self.use_crossover: self.crossover()
        if self.use_mutation: self.mutate()
        self.evaluate(self.children)
        self.select()
        self.calculate_diversity(generation)
        self.store_best_fitness(generation)


    '''
    Copys children from parents and sets their ID's
    '''
    def spawn_children(self):

        self.children = {}

        for child in range(self.num_parents):

            # clear process data
            self.parents[child].clear_process()

            self.children[child] = copy.deepcopy(self.parents[child])
            self.children[child].set_id(uuid.uuid4().hex)
            self.children[child].set_pipes()


    '''
    Mutates all children for a generation
    '''
    def mutate(self):

        for child in self.children:

            self.children[child].mutate()


    '''
    Performs crossover on all children in a generatio
    '''
    def crossover(self):
        #Set up variable with 0, change in next steps
        num_solutions_for_crossover = 0
        #TODO: Want to select how many times it goes

        if c.NUM_SOLUTIONS_TO_CROSSOVER > (int(len(self.children) / 2)):
            num_solutions_for_crossover = int(len(self.children) /2)
        else:
            num_solutions_for_crossover = int(c.NUM_SOLUTIONS_TO_CROSSOVER / 2)

        for idx in range(0,int(num_solutions_for_crossover)):
            #Since self.parents is a dictionary, randomly pick two keys then index to get 2 parents
            #(Note: Keys are index values, e.g. for 10 parents keys are 0-9)
            children_keys = list(self.children.keys())

            key1, key2 = np.random.choice(children_keys, size=2, replace=False)
            child1, child2 = self.children[key1], self.children[key2]

            #[parent1, parent2] = np.random.choice(self.parents, size=2) # pick 2 random parents
            #child1 = copy.deepcopy(child1) # initialize children as perfect copies of their parents
            #child2 = copy.deepcopy(child2)

            child1.solution_crossover(child2)



    '''
    Runs simulated evaluations for each solution and waits till results are recorded before moving on

    Parameters:
        solutions dict[int]=[array(float)]: solutions to be simulated and evaluated
    '''
    def evaluate(self, solutions):

        # starts simulation evaluation of solutions
        for solution in solutions:

            solutions[solution].start_simulation("DIRECT")

        # waits for all solution simulations to finish and record results before moving on
        for solution in solutions:

            solutions[solution].wait_for_simulation_to_end()


    '''
    Selects parents and children to survive to the next generation based on lowest fitness score
    '''
    def select(self):

        # checks each parent child group
        for family in range(self.num_parents):

            parent_fitness = self.parents[family].get_fitness()
            child_fitness = self.children[family].get_fitness()

            if c.PRINT_SEARCH_DATA: print(f"parent: {parent_fitness} || child: {child_fitness}")

            # if child is more fit than parent, replace parent with child
            if child_fitness <= parent_fitness:

                # clear process data
                self.children[family].clear_process()

                self.parents[family] = copy.deepcopy(self.children[family])
                if c.PRINT_SEARCH_DATA: print("Parent Replaced")


    def store_best_fitness(self, generation):

        temp_parents = sorted(self.parents.values(), key=lambda parent: parent.fitness)
        self.fitness_over_time[generation] = temp_parents[0].fitness


    def calculate_diversity(self, generation):

        std_per_gene = []
        population_masses = np.zeros((c.NUM_GRAINS, self.num_parents))
        population_lateral_frictions = np.zeros((c.NUM_GRAINS, self.num_parents))
        population_rolling_frictions = np.zeros((c.NUM_GRAINS, self.num_parents))
        population_spinning_frictions = np.zeros((c.NUM_GRAINS, self.num_parents))

        for index_p, cgmm in enumerate(self.parents):

            for index_g, grain in enumerate(self.parents[index_p].genome):

                population_masses[index_g][index_p] = grain[6]
                population_lateral_frictions[index_g][index_p] = grain[7]
                population_rolling_frictions[index_g][index_p] = grain[8]
                population_spinning_frictions[index_g][index_p] = grain[9]

        diversity_of_genes_across_grains = np.zeros((4, c.NUM_GRAINS))
        for i in range(c.NUM_GRAINS):

            diversity_of_genes_across_grains[0][i] = np.std(population_masses[i]) / (c.MASS_MAX - c.MASS_MIN)
            diversity_of_genes_across_grains[1][i] = np.std(population_lateral_frictions[i]) / (c.FRICTION_MAX - c.FRICTION_MIN)
            diversity_of_genes_across_grains[2][i] = np.std(population_rolling_frictions[i]) / (c.FRICTION_MAX - c.FRICTION_MIN)
            diversity_of_genes_across_grains[3][i] = np.std(population_spinning_frictions[i]) / (c.FRICTION_MAX - c.FRICTION_MIN)

        for i in range(4):

            std_per_gene.append(np.mean(diversity_of_genes_across_grains[i]))

        diversity = np.mean(std_per_gene)
        self.diversity_over_time[generation] = diversity
        self.diversity_per_gene_over_time[generation] = std_per_gene



    # TODO: save fitness and simulation data for graphing and analysis
    def save_data(self):

        fitness_file_name = f"FitnessOverTime_{self.name}.npy"
        diversity_file_name = f"DiversityOverTime_{self.name}.npy"
        gene_diversity_name = f"GeneDiversityOverTime_{self.name}.npy"

        dir = os.path.dirname(os.path.abspath(__file__))
        data_dir_path = os.path.join(dir, "Data")

        if not os.path.isdir(data_dir_path):

            os.mkdir(data_dir_path)

        path = os.path.join(data_dir_path, fitness_file_name)
        np.save(path, self.fitness_over_time)

        path = os.path.join(data_dir_path, diversity_file_name)
        np.save(path, self.diversity_over_time)

        path = os.path.join(data_dir_path, gene_diversity_name)
        np.save(path, self.diversity_per_gene_over_time)


    # run simultation with graphics on to show the best found solution in this test (at the last generation)
    def show_best_solution(self):

        best_solution = 0

        for solution in range(1, self.num_parents):

            if self.parents[solution].get_fitness() > self.parents[best_solution].get_fitness():

                best_solution = solution

        print(f"Best Solution's Fitness: {self.parents[best_solution].get_fitness()}")
        print(f"Target: {self.target[0]}, {self.target[1]}")
        self.parents[best_solution].clear_process()
        self.parents[best_solution].set_pipes()
        self.parents[best_solution].start_simulation("GUI")
        self.parents[best_solution].wait_for_simulation_to_end()
