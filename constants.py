# ----- Logging / Information Control -----

SUPRESS_MESSAGES = True # turns of messages from multiprocesses

PYBULLET_DEBUGGER = False # hides debugger in simulation

PRINT_SEARCH_DATA = False # hides search algorithm print outs

# ----- Simulation Details -----

NUM_ITERS = 500

SIM_SLEEP = 0.0001

FIXED_Z_FORCE = 0 #todo: sHOULD THIS BE 0 OR 90?

# ----- CGMM Details -----
NUM_GRAINS = 11

NUM_GENOME_COLS = 10 #[forceObj_x, forceObj_y, dir_x, dir_y, dir_z, useForceBool, grainMass, grainFriction]

# ----- Video Recording -----

TAKE_VIDEO = True

# ----- Evolutionary Algorithm Hyperparameter Defaults -----

NUM_RUNS = 20

NUM_GENERATIONS = 1000

POPULATION_SIZE = 40


NUM_GRAINS_TO_CROSSOVER = 5

NUM_SOLUTIONS_TO_CROSSOVER = 2


# ----- Target Generation Bounds -----

TARGET_X_MAX = 5.0
TARGET_X_MIN = 0.5

TARGET_Y_MAX = -0.5
TARGET_Y_MIN = -5.0


# ----- Gene Mutation Ranges -----

FORCE_MAGNITUDE_X_BOUND = 1.0
FORCE_MAGNITUDE_Y_BOUND = 1.0

FORCE_DIRECTION_X_BOUND = 1.0
FORCE_DIRECTION_Y_BOUND = 1.0
FORCE_DIRECTION_Z_BOUND = 1.0

MASS_BOUND = 1.0

LATERAL_FRICTION_BOUND = 1.0
ROLLING_FRICTION_BOUND = 1.0
SPINNING_FRICTION_BOUND = 1.0

# ----- Genome Generation Min / Max -----

FORCE_X_MAX = 200.0
FORCE_X_MIN = 50.0
FORCE_Y_MAX = 50.0
FORCE_Y_MIN = -200.0

MASS_MAX = 2.0
MASS_MIN = 0.001

FRICTION_MAX = 3.0
FRICTION_MIN = 0.1
