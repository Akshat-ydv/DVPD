import numpy as np
from collections import Counter

# Calculate Euclidean distance

def euclidean_distance(p1, p2):
    distance = np.sqrt(np.sum((p1 - p2) ** 2))
    return distance

# KNN prediction function

def knn_predict(X_train, y_train, new_point, k):

    distances = []

    # Calculate distance from every training point

    for i in range(len(X_train)):

        dist = euclidean_distance(X_train[i], new_point)

        distances.append((dist, y_train[i]))

    # Sort according to distance

    distances.sort(key=lambda x: x[0])

    # Select K nearest neighbors

    k_neighbors = distances[:k]

    # Get their classes

    labels = [label for dist, label in k_neighbors]

    # Majority voting

    prediction = Counter(labels).most_common(1)[0][0]

    return prediction


# Training dataset

X_train = np.array([
    [2, 3],
    [3, 3],
    [6, 7],
    [7, 8],
    [2, 4],
    [8, 7]
])

y_train = np.array([
    'A',
    'A',
    'B',
    'B',
    'A',
    'B'
])


# New data point

new_point = np.array([5, 6])

# Choose K

k = 3

# Prediction

result = knn_predict(X_train, y_train, new_point, k)

print("Predicted Class:", result)