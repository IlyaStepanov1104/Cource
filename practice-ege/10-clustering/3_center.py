# Найти существующую точку непустого кластера с минимальной суммой евклидовых расстояний до остальных точек. Минимум единственный.
from math import dist

def center(cluster: list[tuple[float, float]]) -> tuple[float, float]:
    best = None
    best_dist = float('inf')

    for p in cluster:
        total = 0.0
        for p1 in cluster:
            total += dist(p, p1)

        if total < best_dist:
            best, best_dist = p, total

    return best




print(center([(0, 0), (1, 0), (8, 0)]), (1, 0))
print(center([(7, 2)]), (7, 2))
