import numpy as np

# Dataset
X = np.array([
    [1, 1],
    [2, 1],
    [3, 2],
    [8, 8],
    [9, 8],
    [10, 9]
])

# Number of clusters
k = 2

# Initial centroids
centroids = np.array([
    [1, 1],
    [8, 8]
])

# Repeat until clusters converge
for iteration in range(100):

    # Assign each point to nearest centroid
    clusters = []

    for point in X:
        distances = []

        for center in centroids:
            d = np.sqrt(np.sum((point - center) ** 2))
            distances.append(d)

        clusters.append(np.argmin(distances))

    clusters = np.array(clusters)

    # Calculate new centroids
    new_centroids = []

    for i in range(k):
        points = X[clusters == i]

        new_centroids.append(np.mean(points, axis=0))

    new_centroids = np.array(new_centroids)

    # Check convergence
    if np.allclose(centroids, new_centroids):
        break

    centroids = new_centroids


# Print results
print("Cluster assignments:", clusters)
print("Final centroids:")
print(centroids)