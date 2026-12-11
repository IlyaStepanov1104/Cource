def distance(a, b):
    return dist(a[:2], b[:2])

def center(cluster):
    return min(cluster, key=lambda a: sum(
        distance(a, b) for b in cluster))

def anticenter(cluster):
    return max(cluster, key=lambda a: sum(
        distance(a, b) for b in cluster))

def read_stars(filename):
    stars = []
    with open(filename) as f:
        for line in f:
            if not line.strip():
                continue
            x, y, *tag = line.replace(',', '.').split()
            stars.append((float(x), float(y), ''.join(tag)))
    return stars

def show_clusters(clusters):
    for cluster in clusters:
        plt.scatter([p[0] for p in cluster],
                    [p[1] for p in cluster], s=5)
    plt.axis('equal')
    plt.grid()
    plt.show()

# Две точки считаются соседями при расстоянии не больше eps.
# Вернуть группы точек, внутри которых можно добраться от любой точки до любой по соседям.
# Порядок групп не важен. Совпадающие координаты могут принадлежать разным записям.
def split_clusters(points, eps):
    remaining = points.copy()
    clusters = []

    while remaining:
        start = remaining.pop()
        stack = [start]
        cluster = [start]
        while stack:
            a = stack.pop()
            neighbors = []
            rest = []
            for b in remaining:
                if distance(a, b) <= eps:
                    neighbors.append(b)
                else:
                    rest.append(b)
            remaining = rest
            stack.extend(neighbors)
            cluster.extend(neighbors)
        clusters.append(cluster)
    return clusters

def load_clusters(filename, n):
    stars = read_stars(filename)
    show_clusters([stars])
    while True:
        eps = float(input('eps: '))
        clusters = split_clusters(stars, eps)
        print('Размеры: ', [len(c) for c in clusters])
        if len(clusters) == n:
            show_clusters(clusters)
            if input('Разбиение соответствует условию? [y/n]: ') == 'y':
                return clusters
            
def is_type(star, color, luminosity):
    tag = star[2]
    return (tag[0] == color and
            tag[2:] == luminosity)

# Вернуть наибольшее расстояние между двумя точками. Для группы из 0 или 1 точки вернуть 0.
def diameter(points):
    pass

