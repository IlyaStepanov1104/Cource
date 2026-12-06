# Частица: (энергия, x, y, признак). Разбить на минимальное число групп с размахом энергий <= radius. Вернуть группы по возрастанию энергии.
Particle = tuple[float, float, float, str]

def split_energy(particles: list[Particle], radius: float) -> list[list[Particle]]:
    pass




particles = [(e, 0.0, 0.0, "I") for e in [1.0, 2.0, 4.0, 5.0, 9.0]]
print(split_energy(particles, 1), [particles[:2], particles[2:4], particles[4:]])
print(split_energy([], 2), [])
edge = [(e, 0.0, 0.0, "I") for e in [1.0, 2.5, 4.0]]
print(split_energy(edge, 2), [edge[:2], edge[2:]])
