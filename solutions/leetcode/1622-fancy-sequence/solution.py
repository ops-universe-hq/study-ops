class Fancy:
    def __init__(self):
        self.a = []
        self.mul = 1
        self.add = 0
        self.mod = 1000000007

    def append(self, val):
        inv = pow(self.mul,-1,self.mod)
        self.a.append((val-self.add)*inv%self.mod)

    def addAll(self, inc):
        self.add = (self.add+inc)%self.mod

    def multAll(self, m):
        self.mul = self.mul*m%self.mod
        self.add = self.add*m%self.mod

    def getIndex(self, idx):
        if idx>=len(self.a):
            return -1
        return (self.a[idx]*self.mul+self.add)%self.mod
