class MinStack:
    def __init__(self):
        self.a=[]
    def push(self,val):
        self.a.append((val,min(val,self.getMin()) if self.a else val))
    def pop(self):
        self.a.pop()
    def top(self):
        return self.a[-1][0]
    def getMin(self):
        return self.a[-1][1]
