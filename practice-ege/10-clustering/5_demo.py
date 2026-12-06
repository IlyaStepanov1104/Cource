# Демоверсия 2027: файл x y vx vy m признак, без заголовка; десятичная запятая. E=m*(vx**2+vy**2)/2. K=4, R=2. Q1 — максимальное расстояние между частицами II одного кластера, Q2 — максимальная энергия центра. Ответ: int(Q1*10000), int(Q2*10000).
from pathlib import Path
from math import dist

Particle = tuple[float, float, float, str]

def read_particles(path: Path) -> list[Particle]:
    pass

def split_energy(particles: list[Particle], radius: float) -> list[list[Particle]]:
    pass

def energy_center(cluster: list[Particle]) -> Particle:
    pass

def max_ii_distance(clusters: list[list[Particle]]) -> float:
    pass

def solve(path: Path) -> tuple[int, int]:
    pass




sample = [(e, 0.0, 0.0, "I") for e in [1.0, 2.0, 3.0, 8.0, 9.0]]
print(energy_center(sample), sample[2])
print(max_ii_distance([[(1, 0, 0, "II"), (2, 3, 4, "II"), (3, 99, 99, "I")], [(10, 100, 100, "II")]]), 5.0)
print(solve(Path(__file__).with_name("demo_27.txt")), (539936, 100704))
