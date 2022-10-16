from Instructions import Intervall
class Box():
    def __init__(self, x=Intervall(0,0), y=Intervall(0,0), z=Intervall(0,0)):
        self.intervalls = [x,y,z]
    
    def get_x(self):
        return self.intervalls[0]

    def get_y(self):
        return self.intervalls[1]

    def get_z(self):
        return self.intervalls[2]

    def set_x(self, x):
        self.intervalls[0] = x

    def set_y(self, y):
        self.intervalls[1] = y

    def set_z(self, z):
        self.intervalls[2] = z
    
    def set_from_instruction(self, instruction):
        self.set_x(instruction.x)
        self.set_y(instruction.y)
        self.set_z(instruction.z)

    def __str__(self):
        return f'x=({self.get_x()}), y=({self.get_y()}), z=({self.get_z()})'
    
    def __repr__(self):
        return str(self)