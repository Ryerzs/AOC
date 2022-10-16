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
        self.intervall = [lower, upper]
    
    def get_lower(self):
        return self.intervall[0]

    def get_upper(self):
        return self.intervall[1]

    def __str__(self):
        return f'{self.get_lower()}..{self.get_upper()}'

    def __repr__(self):
        return str(self)