class Robot:
    def __init__(self, width, height):
        self.w = width-1
        self.h = height-1
        self.distance = 0

    def step(self, num):
        self.distance += num

    def state(self):
        w,h = self.w,self.h
        d = self.distance%(2*(w+h))
        if d==0 and self.distance:
            return [0,0],'South'
        if d<=w:
            return [d,0],'East'
        if d<=w+h:
            return [w,d-w],'North'
        if d<=2*w+h:
            return [2*w+h-d,h],'West'
        return [0,2*(w+h)-d],'South'

    def getPos(self):
        return self.state()[0]

    def getDir(self):
        return self.state()[1]
