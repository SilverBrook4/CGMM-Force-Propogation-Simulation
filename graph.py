import numpy as np
import matplotlib.pyplot as plt
import scikits.bootstrap as bootstrap
import scipy.stats
import glob
import re
import os
import warnings
warnings.filterwarnings('ignore')
plt.style.use('seaborn-v0_8')


def plot_mean_and_bootstrapped_ci_over_time(input_data = None, name = "change me", x_label = "change me", y_label="change me", y_limit = None, plot_bootstrap = True):
    """

    parameters: 
    input_data: (numpy array of shape (max_k, num_repitions)) solution metric to plot
    name: (string) name for legend
    x_label: (string) x axis label
    y_label: (string) y axis label

    returns:
    None
    """

    # init
    confidence_intervals = []
    highs = []
    lows = []
    means = []

    # loop on every k value
    for k in range(len(input_data)):

        fitness_for_k = []
        for i in range(len(input_data[k])):

            fitness_for_k.append(input_data[k][i])

        # get confidence interval and store highs and lows and means
        confidence_intervals.append(bootstrap.ci(data=fitness_for_k, statfunction=np.mean, alpha=0.05))
        lows.append(confidence_intervals[k][0])
        highs.append(confidence_intervals[k][1])
        means.append(np.mean(fitness_for_k))

    ks = np.arange(len(input_data))
    plt.plot(ks, means, label=name)
    plt.fill_between(ks, highs, lows, alpha=0.3)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.legend()


def load_data(folder):

    tests = ["CrossoverNoMutation", "MutationNoCrossover", "MutationAndCrossover"]
    fitness = {}
    diversity = {}
    gene_diversity = {}

    for test in tests:

        fitness_runs = []
        diversity_runs = []
        gene_runs = []

        files = glob.glob(f"{folder}/FitnessOverTime_{test}*.npy")
        files.sort(key=lambda f: int(re.search(r"(\d+)\.npy$", f).group(1)))

        for fitness_file in files:
            run_number = re.search(r"(\d+)\.npy$", fitness_file).group(1)

            fitness_runs.append(np.squeeze(np.load(fitness_file)))
            diversity_runs.append(np.squeeze(np.load(f"{folder}/DiversityOverTime_{test}{run_number}.npy")))
            gene_runs.append(np.load(f"{folder}/GeneDiversityOverTime_{test}{run_number}.npy"))

        fitness[test] = np.array(fitness_runs).T
        diversity[test] = np.array(diversity_runs).T
        gene_diversity[test] = np.array(gene_runs)

    return fitness, diversity, gene_diversity


if __name__ == "__main__":

    # extract data
    dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(dir, "Data")
    fitness, diversity, gene_diversity = load_data(path)

    fitness_test1 = fitness["MutationNoCrossover"]
    fitness_test2 = fitness["CrossoverNoMutation"]
    fitness_test3 = fitness["MutationAndCrossover"]

    diversity_test1 = diversity["MutationNoCrossover"]
    diversity_test2 = diversity["CrossoverNoMutation"]
    diversity_test3 = diversity["MutationAndCrossover"]

    gene_test1 = gene_diversity["MutationNoCrossover"]
    gene_test2 = gene_diversity["CrossoverNoMutation"]
    gene_test3 = gene_diversity["MutationAndCrossover"]

    # plot fitness
    plt.figure()
    plt.title("Fitness Over Generational Time")
    plot_mean_and_bootstrapped_ci_over_time(fitness_test1, "Mutation Without Crossover", "Generation", "Fitness")
    plot_mean_and_bootstrapped_ci_over_time(fitness_test2, "Crossover Without Mutation", "Generation", "Fitness")
    plot_mean_and_bootstrapped_ci_over_time(fitness_test3, "Mutation and Crossover", "Generation", "Fitness")
    plt.savefig("fitness_over_time.png", dpi=200, bbox_inches="tight")
    plt.close()

    # plot diversity
    plt.figure()
    plt.title("Diversity Over Generational Time")
    plot_mean_and_bootstrapped_ci_over_time(diversity_test1, "Mutation Without Crossover", "Generation", "Diversity")
    plot_mean_and_bootstrapped_ci_over_time(diversity_test2, "Crossover Without Mutation", "Generation", "Diversity")
    plot_mean_and_bootstrapped_ci_over_time(diversity_test3, "Mutation and Crossover", "Generation", "Diversity")
    plt.savefig("diversity_over_time.png", dpi=200, bbox_inches="tight")
    plt.close()

    # plot gene diversity
    genes = ["Mass", "Lateral friction", "Rolling friction", "Spinning friction"]
    plt.figure(figsize=(10, 8))
    plt.suptitle("Diversity of Genes Over Generational Time")
    for g in range(4):
        plt.subplot(2, 2, g + 1)                      # panels numbered 1 to 4
        plot_mean_and_bootstrapped_ci_over_time(gene_test1[:, g, :].T, "Mutation Without Crossover", "Generation", "Diversity")
        plot_mean_and_bootstrapped_ci_over_time(gene_test2[:, g, :].T, "Crossover Without Mutation", "Generation", "Diversity")
        plot_mean_and_bootstrapped_ci_over_time(gene_test3[:, g, :].T, "Mutation and Crossover", "Generation", "Diversity")
        plt.title(genes[g])
    plt.tight_layout()
    plt.savefig("gene_diversity_over_time.png", dpi=200)
    plt.close()
