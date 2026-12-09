import pybullet as p
import os

class World:

    # loads world files and initilizes world
    def __init__(self, id):

        #Create plane
        self.planeId = p.loadURDF("plane.urdf")
        self.objects = p.loadSDF(f"world_{id}.sdf")
        os.system(f"rm world_{id}.sdf")

