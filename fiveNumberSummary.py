import numpy as np

# Dataset
data = [10, 20, 30, 40, 50, 60, 70, 80, 90]

# Five number summary

minimum = np.min(data)
Q1 = np.percentile(data, 25)
median = np.percentile(data, 50)
Q3 = np.percentile(data, 75)
maximum = np.max(data)

# Print results

print("Minimum:", minimum)
print("Q1:", Q1)
print("Median:", median)
print("Q3:", Q3)
print("Maximum:", maximum)
