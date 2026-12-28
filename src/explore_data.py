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
first_samples = emg[:100, :]
channel_mean = np.mean(emg, axis=1)
sorted_function = np.sort(first_samples)
unique_values = np.unique(first_samples)

print("First five samples:", first_samples)
print("Channel mean:", channel_mean)
print("Sorted function:", sorted_function)
print("Unique values:", unique_values)

plt.figure(figsize=(12, 4))

plt.plot(emg[:2000, 0])

plt.title("Raw EMG Signal - Channel 1")
plt.xlabel("Sample Number")
plt.ylabel("EMG Amplitude")

plt.show()