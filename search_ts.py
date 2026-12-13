from truncated_selection import TruncatedSelection
import numpy as np
import constants as c

def run(test, num_test, use_mutation, use_crossover):

    test = TruncatedSelection(test=test, num_test=num_test, use_mutation=use_mutation, use_crossover=use_crossover)

    test.evolve()

    test.save_data()

    test.show_best_solution()

    #Need to get the fitness and diversity arrays to make the full array for each run? (or compile them all together from all the files)
    #Call func to store data for this run?


if __name__ == "__main__":

    for i in range(c.NUM_RUNS):

        run("MutationNoCrossover", i, True, False)
        run("CrossoverNoMutation", i, False, True)
        run("MutationAndCrossover", i, True, True)




