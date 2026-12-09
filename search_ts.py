from truncated_selection import TruncatedSelection
import numpy as np
import constants as c

def run():

    test = TruncatedSelection()

    test.evolve()

    test.save_data()

    test.show_best_solution()

    #Need to get the fitness and diversity arrays to make the full array for each run? (or compile them all together from all the files)
    #Call func to store data for this run?


if __name__ == "__main__":

    #TODO: Here is where we'd do the run multiple times?

    fitness_runs_gens = np.zeros((c.NUM_RUNS, c.NUM_GENERATIONS))
    diversity_runs_gens = np.zeros((c.NUM_RUNS, c.NUM_GENERATIONS))
    for i in range(0, c.NUM_RUNS):
        run()
        
