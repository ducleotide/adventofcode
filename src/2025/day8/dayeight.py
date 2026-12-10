import math


class Point:
    def __init__(self, x: int, y: int, z: int):
        self.x = x
        self.y = y
        self.z = z
        self.distances: dict[Point, float] = {}

    def __repr__(self):
        return f"Point({self.x}, {self.y}, {self.z})"


def euclidean_distance(point1: Point,
                       point2: Point) -> float:
    """
    Calculate the Euclidean distance between two 3D points.

    Args:
        point1: the first point
        point2: the second point

    Returns:
        float: The Euclidean distance between the two points
    """
    return math.sqrt((point2.x - point1.x)**2 + (point2.y - point1.y)**2 + (point2.z - point1.z)**2)


def calc_distance(point: Point, other_point: Point) -> float:
    """
    Calculate the euclidean distance between two 3D points.
    :param other_point:
    :return: the euclidean distance between the two 3D points
    """
    distance = euclidean_distance(point, other_point)
    other_point.distances[other_point] = distance
    return distance


def load_points(filename) -> tuple[list[Point],
                                   list[Point],
                                   list[Point]]:
    # load the points and store into data structure(s) sorted by x y and z
    points = []
    
    # Read points from file
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if line:  # Skip empty lines
                x, y, z = map(int, line.split(','))
                point = Point(x, y, z)
                points.append(point)
    
    # Sort by x, y, and z coordinates
    points_sorted_by_x = sorted(points, key=lambda p: p.x)
    points_sorted_by_y = sorted(points, key=lambda p: p.y)
    points_sorted_by_z = sorted(points, key=lambda p: p.z)
    
    return points_sorted_by_x, points_sorted_by_y, points_sorted_by_z


def main():
    import argparse

    arg_parser = argparse.ArgumentParser()
    arg_parser.add_argument('file')
    args = arg_parser.parse_args()

    points_x, points_y, points_z = load_points(args.file)

    point_distances: dict[Point,
                          dict[Point, float]] = {}

    distance_points: dict[float, list[tuple[ Point, Point]]] = {}
    min_point_distances: list[tuple[Point, Point]]

    def in_point_distances(p1: Point, p2: Point) -> bool:
        if p1 in point_distances:
            if p2 in point_distances:
                return True
        elif p2 in point_distances:
            if p1 in point_distances:
                return True

        return False

    distances = []
    for point1 in points_x:
        # distances: dict[tuple[int, int, int], float] = {}
        for point2 in points_x:
            print(f"points {point1}, {point2}")

            point_dist = euclidean_distance(point1, point2)
            if point1 != point2: # and not in_point_distances(point1, point2):
                print(f"point {point1}, {point2} distance is {point_dist}")
                if point1 not in point_distances:
                    point_distances[point1] = {}
                point_distances[point1][point2] = point_dist
                if point_dist not in distance_points:
                    distance_points[point_dist] = []
                distance_points[point_dist].append((point1, point2))
                distances.append(point_dist)

            # point_distances[point1][point2] = point_dist
            # min_point = (point2, point_dist)
        # point_distances[point1] = min_point

    # 10 shortest distances
    sorted_distances = sorted(list(distance_points.keys()))
    size_of_list = len(sorted_distances)

    for i in range(10):
        distance_val = sorted_distances[i]
        print(f"dis[{i}]: {distance_val}")
        print(f"distance_points[{distance_val}]: length {len(distance_points[distance_val])}")
    #
    # mult = 1
    # for distance in sorted_distances[size_of_list-3:]:
    #     print(f"largest: {distance}")
    #     mult *= distance
    # print(f"mult: {mult}")


if __name__ == '__main__':
    main()
