class Instructions():
    def __init__(self, action, x, y, z):
        self.action = action
        self.x = x
        self.y = y
        self.z = z
    
    def __str__(self):
        return f'{self.action} x={self.x}, y={self.y}, z={self.z}'
    def __repr__(self):
        return str(self)

class Intervall():
    def __init__(self, lower, upper):
        self.lower = lower
        self.upper = upper

    def __str__(self):
        return f'{self.lower}..{self.upper}'

    def __repr__(self):
        return str(self)