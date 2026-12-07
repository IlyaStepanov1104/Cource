# Построить диаграмму рассеяния точек с одинаковым масштабом осей и сеткой. Matplotlib требуется только для этого упражнения.
import matplotlib.pyplot as plt

def plot_points(points: list[tuple[float, float]]) -> None:
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    plt.scatter(xs, ys)
    plt.axis("equal")
    plt.grid()
    plt.show()



print(plot_points([(1, 4), (2, 5), (3, 6)]), None)
# После реализации на графике должны быть три заданные точки.
