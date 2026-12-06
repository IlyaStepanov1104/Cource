# Прочитать пары координат из файла: первая строка X Y, дроби с запятой. Вернуть список (x, y).
from pathlib import Path

def read_points(path: Path) -> list[tuple[float, float]]:
    pass




print(read_points(Path(__file__).with_name("points_sample.txt")), [(1.2, 3.4), (2.1, 4.0), (-1.5, 2.7)])
