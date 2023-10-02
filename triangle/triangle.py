def equilateral(sides):
    x, y, z = sides
    return x == y == z != 0


def isosceles(sides):
    x, y, z = sides
    return valid(sides) and ((x == y) or (y == z) or (z == x))


def scalene(sides):
    x, y, z = sides
    return valid(sides) and ((x != y) and (y != z) and (z != x))


def valid(sides):
    x, y, z = sides
    return x + y > z and y + z > x and z + x > y
