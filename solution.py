import pyrosim.pyrosim as pyrosim
from multiprocess import Process, Pipe
from simulate import run
import constants as c
import numpy as np
import random

class Solution: #(genome is a solution), calls functions to create files

    def __init__(self, id, target=[1,1]):

        self.randomize_genome()

        #Direction and magnitude of force, grain mass and radius TODO: Fix solution ID later
        self.id  = id
        self.target = target

        # set up multiprocessing
        self.process = None
        self.parent_connection, self.child_connection = Pipe()


    def set_id(self, id):

        self.id = id


    def set_pipes(self):

        self.parent_connection, self.child_connection = Pipe()


    def clear_process(self):

        self.process = None
        self.parent_connection = None
        self.child_connection = None


    '''
    Generates all of the grain files in the CGMM based off the solutions genome

    Parameters:
        radius (float): radius of the grains
        height (float): height of the grains
    '''
    def create_cgmm(self, radius, height):

        y = radius + 0.35 # y displacement of the grains

        self.create_grain(0, [-6 * radius, 2 * y, height / 2], radius, height, self.genome[0][6], self.genome[0][7], self.genome[0][8], self.genome[0][9])
        self.create_grain(1, [-4 * radius, 2 * y, height / 2], radius, height, self.genome[1][6], self.genome[1][7], self.genome[1][8], self.genome[1][9])
        self.create_grain(2, [-2 * radius, 2 * y, height / 2], radius, height, self.genome[2][6], self.genome[2][7], self.genome[2][8], self.genome[2][9])
        self.create_grain(3, [0, 2 * y, height / 2], radius, height, self.genome[3][6], self.genome[3][7], self.genome[3][8], self.genome[3][9])
        self.create_grain(4, [-5 * radius, y, height / 2], radius, height, self.genome[4][6], self.genome[4][7], self.genome[4][8], self.genome[4][9])
        self.create_grain(5, [-3 * radius, y, height / 2], radius, height, self.genome[5][6], self.genome[5][7], self.genome[5][8], self.genome[5][9])
        self.create_grain(6, [-radius, y, height / 2], radius, height, self.genome[6][6], self.genome[6][7], self.genome[6][8], self.genome[6][9])
        self.create_grain(7, [-6 * radius, 0, height / 2], radius, height, self.genome[7][6], self.genome[7][7], self.genome[7][8], self.genome[7][9])
        self.create_grain(8, [-4 * radius, 0, height / 2], radius, height, self.genome[8][6], self.genome[8][7], self.genome[8][8], self.genome[8][9])
        self.create_grain(9, [-2 * radius, 0, height / 2], radius, height, self.genome[9][6], self.genome[9][7], self.genome[9][8], self.genome[9][9])
        self.create_grain(10, [0, 0, height / 2], radius, height, self.genome[10][6], self.genome[10][7], self.genome[10][8], self.genome[10][9])


    '''
    Generates indevidual grain's URDF file

    Parameters:
        pos array(float): [x, y, z] position of the grain
        radius (float): radius of the grain
        mass (float): mass of the grain
    '''
    def create_grain(self, index, pos, radius, height, mass, lateral_friction, rolling_friction, spinning_friction):

        # start file creation
        pyrosim.Start_URDF(f"grain_{self.id}_{str(index)}.urdf")

        pyrosim.Send_Cylinder(name="Grain",
                             pos=pos,
                             radius=radius,
                             height=height,
                             mass=mass,
                             lateral_friction=lateral_friction,
                             rolling_friction=rolling_friction,
                             spinning_friction=spinning_friction)

        # end file creation and save
        pyrosim.End()


    def create_target(self, target_x, target_y):

        pyrosim.Start_SDF(f"world_{self.id}.sdf")

        pyrosim.Send_Cube(name="target", pos=[target_x, target_y, 1.0], size=[0.25, 0.25, 0.25], mass=0.0)

        pyrosim.End()


    def randomize_genome(self):

        self.genome = np.zeros((c.NUM_GRAINS, c.NUM_GENOME_COLS))

        for grain in range(len(self.genome)):

            if grain == 0:

                self.genome[grain][0] = True

            else:

                self.genome[grain][0] = False

            self.genome[grain][1] = np.random.uniform(c.FORCE_X_MIN, c.FORCE_X_MAX)
            self.genome[grain][2] = np.random.uniform(c.FORCE_Y_MIN, c.FORCE_Y_MAX)
            self.genome[grain][3] = -6 * 0.5
            self.genome[grain][4] = 2 * (0.5 + 0.35)
            self.genome[grain][5] = 0.25 / 2
            self.genome[grain][6] = np.random.uniform(c.MASS_MIN, c.MASS_MAX)
            self.genome[grain][7] = np.random.uniform(c.FRICTION_MIN, c.FRICTION_MAX)
            self.genome[grain][8] = np.random.uniform(c.FRICTION_MIN, c.FRICTION_MAX)
            self.genome[grain][9] = np.random.uniform(c.FRICTION_MIN, c.FRICTION_MAX)


    def setup_genome(self):

        #[forceObj_x, forceObj_y, dir_x, dir_y, dir_z, useForceBool, grainMass, grainFriction]
        self.genome = np.zeros((c.NUM_GRAINS, c.NUM_GENOME_COLS))

        #TODO: Is it possible to make this more efficient?
        for row in range(0, len(self.genome)):
            #Only grain 0 will receive an input force, currently
            if row == 0:
                self.genome[row][0] = True #useForceBool
                self.genome[row][1] = 100 #forceObj_x
                self.genome[row][2] = -100 #forceObj_y
                self.genome[row][3] = -6 * 0.5 #dir_x (starting pos x of grain 0)
                self.genome[row][4] = 2 * (0.25+.035) #dir_y (starting pos y of grain 0)
                self.genome[row][5] = 0.25 / 2 #dir_z (starting pos z of grain 0)

            else:

                #self.genome idx 0-4 pertain to the force. 
                # Will keep at 0 for the grains that don't have a force directly applied
                self.genome[row][0] = False #useForceBool

            self.genome[row][6] = 1 #starting mass of grain
            self.genome[row][7] = 1.0 # lateral friction
            self.genome[row][8] = 1.0 # rolling friction
            self.genome[row][9] = 1.0 # spinning friction

    '''
    Mutates the CGMM's genome

    Parameters:
        num_grains_mutated (int): number of grains to mutate in genome
        num_genes_mutated: (int): number of genes to mutate in a grain's genome
        learning_rate: (int): how much to scale mutations by
    '''
    def mutate(self, num_grains_mutated=1, num_genes_mutated=1, learning_rate=1.0):

        # get grains to mutate
        grains_to_mutate = random.sample(list(range(len(self.genome))), num_grains_mutated)

        # mutate each grain
        for _, grain in enumerate(grains_to_mutate):

            # check if grain outputs a force
            if self.genome[grain][0] == True: # outputs force

                genes_to_mutate = random.sample(list(range(1, len(self.genome[grain]))), num_genes_mutated)

                for _, gene in enumerate(genes_to_mutate):

                    self.mutate_gene(grain, gene, learning_rate)

            else: # doesnt output force

                genes_to_mutate = random.sample(list(range(6, len(self.genome[grain]))), num_genes_mutated)

                for _, gene in enumerate(genes_to_mutate):

                    self.mutate_gene(grain, gene, learning_rate)


    '''
    Mutates specified gene for a specific grain

    Parameters:
        grain (int): the grain to be mutated
        gene (int): the gene of the grain to be mutated
        learning_rate (float): how much to scale the mutation by
    '''
    def mutate_gene(self, grain, gene, learning_rate):

        match gene:

            case 1: # force magnitude x

                mutation = np.random.uniform(-c.FORCE_MAGNITUDE_X_BOUND, c.FORCE_MAGNITUDE_X_BOUND)
                self.genome[grain][gene] += mutation * learning_rate

                # check that force does not excede maximum or minimum
                if self.genome[grain][gene] > c.FORCE_X_MAX:

                    self.genome[grain][gene] = c.FORCE_X_MAX

                elif self.genome[grain][gene] < c.FORCE_X_MIN:

                    self.genome[grain][gene] = c.FORCE_X_MIN

            case 2: # force magnitude y

                mutation = np.random.uniform(-c.FORCE_MAGNITUDE_Y_BOUND, c.FORCE_MAGNITUDE_Y_BOUND)
                self.genome[grain][gene] += mutation * learning_rate

                # check that force does not excede maximum or minimum
                if self.genome[grain][gene] > c.FORCE_Y_MAX:

                    self.genome[grain][gene] = c.FORCE_Y_MAX

                elif self.genome[grain][gene] < c.FORCE_Y_MIN:

                    self.genome[grain][gene] = c.FORCE_Y_MIN

            case 3: # force direction x

                mutation = np.random.uniform(-c.FORCE_DIRECTION_X_BOUND, c.FORCE_DIRECTION_X_BOUND)
                self.genome[grain][gene] += mutation * learning_rate


            case 4: # force dircetion y

                mutation = np.random.uniform(-c.FORCE_DIRECTION_Y_BOUND, c.FORCE_DIRECTION_Y_BOUND)
                self.genome[grain][gene] += mutation * learning_rate


            case 5: # force direction z

                mutation = np.random.uniform(-c.FORCE_DIRECTION_Z_BOUND, c.FORCE_DIRECTION_Z_BOUND)
                self.genome[grain][gene] += mutation * learning_rate


            case 6: # mass

                mutation = np.random.uniform(-c.MASS_BOUND, c.MASS_BOUND)
                self.genome[grain][gene] += mutation * learning_rate


            case 7: # lateral friction

                mutation = np.random.uniform(-c.LATERAL_FRICTION_BOUND, c.LATERAL_FRICTION_BOUND)
                self.genome[grain][gene] += mutation * learning_rate


            case 8: # rolling friction

                mutation = np.random.uniform(-c.ROLLING_FRICTION_BOUND, c.ROLLING_FRICTION_BOUND)
                self.genome[grain][gene] += mutation * learning_rate


            case 9: # spinning friction

                mutation = np.random.uniform(-c.SPINNING_FRICTION_BOUND, c.SPINNING_FRICTION_BOUND)
                self.genome[grain][gene] += mutation * learning_rate


            case _: # default

                # TODO: probably should add a print statement or error handling
                pass

    '''
    Performs crossover on the CGMM's genome

    Parameters:
      solution2 (Solution): The other solution to perform crossover with

    Returns:
        self.genome and solution2.genoem are updated during the crossover, so there are no separate returns
    '''
    def solution_crossover(self, solution2):

        #TODO: Change so that it mutates the whole chunk at once (1-10 or 6-10)
        #First, pick which grains will be used in crossover (returns a list)
        grains_to_crossover = random.sample(range(0, c.NUM_GRAINS), c.NUM_GRAINS_TO_CROSSOVER)

        for i in range(0, len(grains_to_crossover)):
            grain_idx = grains_to_crossover[i]
            #Second, pick which properties of grains will be used in crossover for this grain
            #Possible properties to use: genome indexes 1,2,3,4,5 for force and 6,7,8,9 for the grain

            #If the grain has an input force, allow idxs 1-10 to be evolved
            if self.genome[grain_idx][0]:
                #Pick properties of this grain for crossover
                temp = self.genome.copy()
                self.genome[grain_idx][1:10] = solution2.genome[grain_idx][1:10] # take the point between the crossover points and swap in the genes from the other parent
                solution2.genome[grain_idx][1:10] = temp[grain_idx][1:10]
            
            #Else (grain does not have an input force), allow only idxs 6-10 to be evolved
            else:
                temp = self.genome.copy()
                self.genome[grain_idx][6:10] = solution2.genome[grain_idx][6:10] # take the point between the crossover points and swap in the genes from the other parent
                solution2.genome[grain_idx][6:10] = temp[grain_idx][6:10]




    # TODO: calls world and CGMM file creators and starts simulation
    def start_simulation(self, direct_or_gui):

        self.create_cgmm(radius=0.5, height=0.25)
        self.create_target(target_x=self.target[0], target_y=self.target[1])

        # TODO: eventually replace with multi threading
        #Calls simulate.run
        self.process = Process(target=run, args=(direct_or_gui, self.id, c.SUPRESS_MESSAGES, self.genome, self.target, self.child_connection)) #simulate.run
        self.process.start()


    # TODO: waits for simulation to end and retrieves fitness (might not need to be implemented now)
    def wait_for_simulation_to_end(self):

        self.fitness = float(self.parent_connection.recv())
        self.process.join()


    '''
    Gets the fitness of the solution

    Returns:
        fitness (float): the solutiopns fitness
    '''
    def get_fitness(self):

        return self.fitness

