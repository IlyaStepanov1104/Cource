from math import dist

from matplotlib import pyplot as plt
from multidict import istr


def distance(a, b):
    return dist(a[:2], b[:2])

def center(cluster):
    return min(cluster, key=lambda a: sum(
        distance(a, b) for b in cluster))

def anticenter(cluster):
    return max(cluster, key=lambda a: sum(
        distance(a, b) for b in cluster))

def read_stars(filename):
    stars = []
    with open(filename) as f:
        for line in f:
            if not line.strip():
                continue
            x, y, *tag = line.replace(',', '.').split()
            stars.append((float(x), float(y), ''.join(tag)))
    return stars

def show_clusters(clusters):
    for cluster in clusters:
        plt.scatter([p[0] for p in cluster],
                    [p[1] for p in cluster], s=5)
    plt.axis('equal')
    plt.grid()
    plt.show()

# Две точки считаются соседями при расстоянии не больше eps.
# Вернуть группы точек, внутри которых можно добраться от любой точки до любой по соседям.
# Порядок групп не важен. Совпадающие координаты могут принадлежать разным записям.
def split_clusters(points, eps):
    remaining = points.copy()
    clusters = []

    while remaining:
        start = remaining.pop()
        stack = [start]
        cluster = [start]
        while stack:
            a = stack.pop()
            neighbors = []
            rest = []
            for b in remaining:
                if distance(a, b) <= eps:
                    neighbors.append(b)
                else:
                    rest.append(b)
            remaining = rest
            stack.extend(neighbors)
            cluster.extend(neighbors)
        clusters.append(cluster)
    return clusters

def load_clusters(filename, n):
    stars = read_stars(filename)
    show_clusters([stars])
    while True:
        eps = float(input('eps: '))
        clusters = split_clusters(stars, eps)
        print('Размеры: ', [len(c) for c in clusters])
        if len(clusters) == n:
            show_clusters(clusters)
            if input('Разбиение соответствует условию? [y/n]: ') == 'y':
                return clusters
            
def is_type(star, color, luminosity):
    tag = star[2]
    return (tag[0] == color and
            tag[2:] == luminosity)

# ФИПИ 577eeD, файл А (2 кластера). Вернуть количество бело-голубых ярких гигантов
# не далее 1,5 от центра самого маленького кластера и расстояние между центрами.
# Расстояние умножить на 10000 и взять целую часть.
def solve_a(clusters):
    small = min(clusters)
    c = center(small)
    a1 = 0
    for p in small:
        if is_type(p, 'B', 'II') and distance(p, c) <= 1.5:
            a1 += 1

    a2 = distance(center(clusters[0]), center(clusters[1]))

    return a1, int(a2 * 10_000)


# Файл Б (3 кластера). Вернуть наибольшее расстояние от центра до жёлтого карлика
# его кластера и наибольшее число оранжевых карликов в одном кластере.
# Расстояние умножить на 10000 и взять целую часть.
def solve_b(clusters):
    centers = [center(c) for c in clusters]
    b1 = 0
    for i in range(len(clusters)):
        for p in clusters[i]:
            if is_type(p, 'G', 'V'):
                b1 = max(b1, distance(p, centers[i]))

    b2 = 0
    for cluster in clusters:
        count = 0
        for p in cluster:
            if is_type(p, 'K', 'V'):
                count += 1
        b2 = max(b2, count)

    return int(b1 * 10_000), b2

# A = load_clusters('course/practice-ege/11-clustering/4_27_A.txt', 2)
# print(solve_a(A))
B = load_clusters('course/practice-ege/11-clustering/4_27_B.txt', 3)
print(solve_b(B))