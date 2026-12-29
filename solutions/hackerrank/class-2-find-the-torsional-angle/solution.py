class Points:
    def __init__(self,x,y,z):
        self.x,self.y,self.z=x,y,z
    def __sub__(a,b):
        return Points(a.x-b.x,a.y-b.y,a.z-b.z)
    def dot(a,b):
        return a.x*b.x+a.y*b.y+a.z*b.z
    def cross(a,b):
        return Points(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x)

    def absolute(self):
        return pow((self.x ** 2 + self.y ** 2 + self.z ** 2), 0.5)
