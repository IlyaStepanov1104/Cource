from typing import Sequence, TypeVar

Coordinates = tuple[float, float] | tuple[float, float, str]
Point = TypeVar("Point", bound=Coordinates)


# Построить точечную диаграмму для каждой группы. Масштабы осей должны совпадать.
def show_clusters(clusters: Sequence[Sequence[Coordinates]]) -> None:
    pass


# Вернуть две группы в порядке слева направо. Точки на границе относятся к правой группе.
def split_by_x(points: list[Point], boundary: float) -> tuple[list[Point], list[Point]] | None:
    pass




if __name__ == "__main__":
    points = [(0, 0), (1, 0), (2, 0), (3, 0), (10, 1), (11, 1)]
    show_clusters([points])
    print(split_by_x(points, 6), ([(0, 0), (1, 0), (2, 0), (3, 0)], [(10, 1), (11, 1)]))
    print(split_by_x([(1, 0), (6, 0)], 6), ([(1, 0)], [(6, 0)]))
