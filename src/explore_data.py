import numpy as np
import matplotlib.pyplot as plt
from scipy.io import loadmat
import os

from pathlib import Path
from scipy.io import loadmat

project_root = Path(__file__).resolve().parent.parent

file_path = project_root / "data" / "S6_A1_E1.mat"

data = loadmat(file_path)
repetition = data["rerepetition"].flatten()

print(data.keys())

emg = data["emg"]
channels = np.arange(1,11)
movement = data["restimulus"].flatten()

rest_emg = emg[movement==0]
movement1_emg = emg[movement==1]
rest_mean = np.mean(rest_emg, axis=0)
movement1_mean = np.mean(movement1_emg, axis=0)

movement9_emg = emg[movement == 9]
movement10_emg = emg[movement == 10]
movement11_emg = emg[movement == 11]

print("Movement 9:", movement9_emg.shape)
print("Movement 10:", movement10_emg.shape)
print("Movement 11:", movement11_emg.shape)

mean9 = np.mean(movement9_emg, axis=0)
mean10 = np.mean(movement10_emg, axis=0)
mean11 = np.mean(movement11_emg, axis=0)

channels = np.arange(1, 11)

plt.figure(figsize=(12, 5))

plt.bar(channels - 0.25, mean9,
        width=0.25, label="Movement 9")

plt.bar(channels, mean10,
        width=0.25, label="Movement 10")

plt.bar(channels + 0.25, mean11,
        width=0.25, label="Movement 11")

plt.xlabel("EMG Channel")
plt.ylabel("Mean EMG Amplitude")
plt.title("EMG Activation Across Movements")
plt.xticks(channels)
plt.legend()

plt.tight_layout()
chosen_movements = [9, 10, 11]
mask = (movement == 9) & (repetition == 1)
segment = emg[mask]

print("Segment shape:", segment.shape)
plt.figure(figsize=(12, 5))

plt.plot(segment[:, 2])

plt.title("Movement 9 - Repetition 1 - Channel 3")
plt.xlabel("Sample Number")
plt.ylabel("EMG Amplitude")

plt.show()