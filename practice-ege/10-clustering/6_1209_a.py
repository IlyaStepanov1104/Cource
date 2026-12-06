# ID 1209, файл A: 2 кластера в непересекающихся прямоугольниках 7x7. Центр — существующая точка с минимальной суммой евклидовых расстояний. Вернуть модули целых частей средних x и y центров, умноженных на 10000. Файл начинается с X Y.
from pathlib import Path
from math import dist

Point = tuple[float, float]

def solve(path: Path) -> tuple[int, int]:
    pass




print(solve(Path(__file__).with_name("geometry_sample.txt")), (40000, 0))
print("Ответ для A:", solve(Path(__file__).with_name("1209_A.txt")))
