from math import sqrt


def distance(a, b):
    return sqrt(sum((a[i] - b[i]) ** 2 for i in range(len(a))))


def nearest(points, query, k):
    distances = [(distance(points[i], query), i) for i in range(len(points))]

    distances.sort()

    result = [distances[i][1] for i in range(len(points))]

    return result[:k]


def predict_class(points, labels, query, k):
    indices = nearest(points, query, k)
    votes = {}

    for i in indices:
        label = labels[i]
        if label not in votes:
            votes[label] = 0

        votes[label] += 1

    best_label = None
    best_count = 0

    for label in votes:
        if votes[label] > best_count:
            best_count = votes[label]
            best_label = label

    return best_label

def predict_value(points, values, query, k):
    indices = nearest(points, query, k)
    total = 0

    for i in indices:
        total += values[i]

    return total / k
