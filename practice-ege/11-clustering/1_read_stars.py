from pathlib import Path

Star = tuple[float, float, str]


# Прочитать координаты и тип каждой звезды. Заголовка нет, дроби записаны с запятой.
def read_stars(path: Path) -> list[Star] | None:
    pass


# Проверить, соответствует ли звезда заданным спектральному классу и классу светимости.
def is_type(star: Star, color: str, luminosity: str) -> bool | None:
    pass




if __name__ == "__main__":
    print(read_stars(Path(__file__).with_name("stars_sample.txt")),
          [(1.2, 3.4, "G2V"), (2.1, 4.0, "VII"), (-1.5, 2.7, "B7II")])
    print(is_type((1.2, 3.4, "G2V"), "G", "V"), True)
    print(is_type((1.2, 3.4, "G2IV"), "G", "V"), False)
    print(is_type((2.1, 4.0, "VII"), "G", "V"), False)
