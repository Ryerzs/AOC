from Instructions import Intervall
class Box():
    def __init__(self, x=Intervall(0,0), y=Intervall(0,0), z=Intervall(0,0)):
        self.x = x
        self.y = y
        self.z = z

    def __str__(self):
        return f'x=({self.x.lower},{self.x.upper}), y=({self.y.lower},{self.y.upper}), z=({self.z.lower},{self.z.upper})'