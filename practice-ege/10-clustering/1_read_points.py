# Прочитать пары координат из файла: первая строка X Y, дроби с запятой. Вернуть список (x, y).
from pathlib import Path

def read_points(path: Path) -> list[tuple[float, float]]:
    points = []
    with path.open() as file:
        for index, line in enumerate(file):
            if index == 0:
                continue
            x, y = map(float, line.replace(',', '.').split())
            points.append((x, y))
    return points

print(read_points(Path(__file__).with_name("points_sample.txt")), [(1.2, 3.4), (2.1, 4.0), (-1.5, 2.7)])
