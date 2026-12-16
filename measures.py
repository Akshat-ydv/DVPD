import numpy as np
import statistics as st

# Dataset
data = [10, 20, 20, 30, 40, 50, 60, 70, 80, 90]

# Measures of Central Tendency

mean = np.mean(data)
median = np.median(data)
mode = st.multimode(data)

print("MEASURES OF CENTRAL TENDENCY")
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)


# Measures of Dispersion

minimum = np.min(data)
maximum = np.max(data)

# Range
r = maximum - minimum

# Variance and Standard Deviation
variance = np.var(data)
std_dev = np.std(data)

# Five Number Summary
Q1 = np.percentile(data, 25)
Q3 = np.percentile(data, 75)

# Interquartile Range
IQR = Q3 - Q1


print("\nMEASURES OF DISPERSION")
print("Minimum:", minimum)
print("Maximum:", maximum)
print("Range:", r)
print("Variance:", variance)
print("Standard Deviation:", std_dev)
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)