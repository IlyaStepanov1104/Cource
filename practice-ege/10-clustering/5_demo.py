# Демоверсия 2027: файл x y vx vy m признак, без заголовка; десятичная запятая. E=m*(vx**2+vy**2)/2. K=4, R=2. Q1 — максимальное расстояние между частицами II одного кластера, Q2 — максимальная энергия центра. Ответ: int(Q1*10000), int(Q2*10000).
from pathlib import Path
from math import dist

Particle = tuple[float, float, float, str]

def read_particles(filename: str) -> list[Particle]:
    points = []
    for line in open(filename):
        x, y, vx, vy, m, tag = line.replace(',', '.').split()
        x, y, vx, vy, m = map(float, (x, y, vx, vy, m))
        E = m*(vx**2 + vy**2) / 2
        points.append((E, x, y, tag))
    return points

def split_energy(particles: list[Particle], radius: float) -> list[list[Particle]]:
    ordered = sorted(particles, key=lambda p: p[0])
    clusters = []
    for p in ordered:
        if len(clusters) == 0 or p[0] - clusters[-1][0][0] > radius:
            clusters.append([])
        clusters[-1].append(p)
    return clusters

def energy_center(cluster: list[Particle]) -> Particle:
    n = len(cluster)
    return cluster[n // 2]

def max_ii_distance(clusters: list[list[Particle]]) -> float:
    best = None
    for cluster in clusters:
        selected = [p for p in cluster if p[3] == 'II']
        for i in range(len(selected)):
            for j in range(i + 1, len(selected)):
                current = dist(selected[i][1:3], selected[j][1:3])
                if best is None or current > best:
                    best = current
    return best

def solve(filename: str) -> tuple:
    points = read_particles(filename)
    clusters = split_energy(points, 2)
    e = energy_center(clusters[-1])[0]
    return max_ii_distance(clusters)*10000, e*10000


print(solve("demo_27.txt"), (539936, 100704))
