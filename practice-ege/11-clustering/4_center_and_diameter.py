from typing import TypeVar

Coordinates = tuple[float, float] | tuple[float, float, str]
Point = TypeVar("Point", bound=Coordinates)


# Вернуть точку непустого кластера с наименьшей суммой расстояний до остальных.
def center(cluster: list[Point]) -> Point | None:
    pass


# Вернуть точку непустого кластера с наибольшей суммой расстояний до остальных.
def anticenter(cluster: list[Point]) -> Point | None:
    pass


# Вернуть наибольшее расстояние между двумя точками. Для группы из 0 или 1 точки вернуть 0.
def diameter(points: list[Point]) -> float | None:
    pass




if __name__ == "__main__":
    cluster = [(0, 0), (1, 0), (3, 0)]
    print(center(cluster), (1, 0))
    print(anticenter(cluster), (3, 0))
    print(diameter(cluster), 3.0)
    print(diameter([(1, 0)]), 0.0)
