from scipy import stats
data = [1, 2, 2, 3, 4, 2, 5]
result = stats.mode(data)
print("Mode =", result.mode)

from scipy import stats
data = [1, 1, 2, 2, 3, 4]
result = stats.multimode(data)
print("Modes =", result)