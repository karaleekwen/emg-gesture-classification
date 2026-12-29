import numpy as np
from scipy.io import loadmat
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

data = loadmat(project_root / "data" / "S6_A1_E1.mat")

emg = data["emg"]
movement = data["restimulus"].flatten()
repetition = data["rerepetition"].flatten()

fs = 100