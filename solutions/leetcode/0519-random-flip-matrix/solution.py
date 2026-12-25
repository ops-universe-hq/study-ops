class Solution:
    def __init__(self,m,n):
        self.m,self.n=m,n
        self.reset()
    def flip(self):
        import random
        k=random.randrange(self.left)
        self.left-=1
        x=self.d.get(k,k)
        self.d[k]=self.d.get(self.left,self.left)
        return list(divmod(x,self.n))
    def reset(self):
        self.d={}
        self.left=self.m*self.n
