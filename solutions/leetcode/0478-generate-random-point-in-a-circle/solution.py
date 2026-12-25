class Solution:
    def __init__(self,radius,x_center,y_center):
        self.r,self.x,self.y=radius,x_center,y_center
    def randPoint(self):
        import random,math
        a=random.random()*math.tau
        r=self.r*math.sqrt(random.random())
        return [self.x+r*math.cos(a),self.y+r*math.sin(a)]
