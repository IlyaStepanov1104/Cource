from typing import TypeVar

Coordinates = tuple[float, float] | tuple[float, float, str]
Point = TypeVar("Point", bound=Coordinates)


# Две точки считаются соседями при расстоянии не больше eps.
# Вернуть группы точек, внутри которых можно добраться от любой точки до любой по соседям.
# Порядок групп не важен. Совпадающие координаты могут принадлежать разным записям.
def split_clusters(points: list[Point], eps: float) -> list[list[Point]] | None:
    pass




if __name__ == "__main__":
    points = [(0, 0), (1, 0), (2, 0), (3, 0), (10, 1), (11, 1)]
    print(sorted(map(len, split_clusters(points, 1.1) or [])), [2, 4])
    print(sorted(map(len, split_clusters(points, 1) or [])), [2, 4])
    print(sorted(map(len, split_clusters(points, 0.5) or [])), [1, 1, 1, 1, 1, 1])
    print(sorted(map(len, split_clusters([(0, 0), (0, 0), (2, 0)], 0) or [])), [1, 2])
