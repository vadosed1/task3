#варіант 9
class Vector:
    def __init__(self, coordinates):
        self.coordinates = coordinates
    def __eq__(self, other):
        return self.coordinates == other.coordinates

coords1 = list(map(int, input("Введіть координати першого вектора через пробіл: ").split()))
coords2 = list(map(int, input("Введіть координати другого вектора через пробіл: ").split()))

v1 = Vector(coords1)
v2 = Vector(coords2)

if v1 == v2:
    print("Вектори рівні")
else:
    print("Вектори не рівні")
