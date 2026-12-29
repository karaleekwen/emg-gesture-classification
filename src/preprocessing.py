import numpy as np
from scipy.io import loadmat
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

data = loadmat(project_root / "data" / "S6_A1_E1.mat")

emg = data["emg"]
movement = data["restimulus"].flatten()
repetition = data["rerepetition"].flatten()

fs = 100

assert len(emg) == len(movement) == len(repetition)

print("EMG shape:", emg.shape)
print("Movement shape:", movement.shape)
print("Repetition shape:", repetition.shape)

print("NaN values:", np.isnan(emg).sum())
print("Infinite values:", np.isinf(emg).sum())

channel_min = np.min(emg, axis=0)
channel_max = np.max(emg, axis=0)
channel_mean = np.mean(emg, axis=0)
channel_std = np.std(emg, axis=0)

for i in range(emg.shape[1]):

    print(f"Channel {i+1}")
    print("Min:", channel_min[i])
    print("Max:", channel_max[i])
    print("Mean:", channel_mean[i])
    print("Standard deviation:", channel_std[i])
    print()

chosen_movements = [9, 10, 11]

for movement_id in chosen_movements:

    count = np.sum(movement == movement_id)

    print(f"Movement {movement_id}: {count} samples")

for movement_id in chosen_movements:

    for rep_id in range(1, 11):

        mask = ((movement == movement_id) &
                (repetition == rep_id))

        indices = np.where(mask)[0]

        continuous = (
            len(indices) > 0
            and np.all(np.diff(indices) == 1)
        )

        print(
            f"Movement {movement_id}, "
            f"Rep {rep_id}: "
            f"{len(indices)} samples, "
            f"Continuous: {continuous}"
        )