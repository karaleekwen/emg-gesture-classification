import numpy as np
import matplotlib.pyplot as plt
from scipy.io import loadmat

data = loadmat("data/s6_A1_E1.mat")

print(data.keys())

emg = data["emg"]
# print("Shape:", emg.shape)
# print("Dimensions:", emg.ndim)
# print("Data type:", emg.dtype)
# print("First five samples:")
print(emg[:5])