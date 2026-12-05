import numpy as np
f = np.loadtxt('temps_10days.txt', comments='#')
print(f.shape)
print(f"mean = {f.mean()} min = {f.min()} max = {f.max()}")
print(f"temp > 25: {len(f[f > 25])} temp < 18: {len(f[f < 18])}")
f2dim = f.reshape(10, 24)
print('mean (reshpe(10, 24) + axis = 1):\n' + "|".join(f'{x:.4f}' for x in f2dim.mean(axis = 1)))
for i in range(10):
    print(f"day: {i + 1} hour: {f2dim.argmax(axis = 1)[i]} temp: {f2dim.max(axis = 1)[i]}")
print(f"anomaly:\n    amount: {len(f[np.abs(f - f.mean()) > (3 * f.std())])}\n    values: " + " ".join(f"{x}" for x in f[np.abs(f - f.mean()) > (3 * f.std())]))

