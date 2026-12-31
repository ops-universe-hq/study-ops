class TwoStacks:
    def __init__(self):
        self.a=[None]*100
        self.l=0
        self.r=len(self.a)
    def push1(self,x):
        if self.l<self.r:
            self.a[self.l]=x
            self.l+=1
    def push2(self,x):
        if self.l<self.r:
            self.r-=1
            self.a[self.r]=x
    def pop1(self):
        if not self.l: return -1
        self.l-=1
        return self.a[self.l]
    def pop2(self):
        if self.r==len(self.a): return -1
        self.r+=1
        return self.a[self.r-1]
