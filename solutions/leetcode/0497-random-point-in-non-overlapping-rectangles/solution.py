class Solution:
    def __init__(self,rects):
        self.rects=rects
        self.p=[0]
        for a,b,c,d in rects:
            self.p.append(self.p[-1]+(c-a+1)*(d-b+1))
    def pick(self):
        import random,bisect
        k=random.randrange(self.p[-1])
        i=bisect.bisect_right(self.p,k)-1
        a,b,c,d=self.rects[i]
        y,x=divmod(k-self.p[i],c-a+1)
        return [a+x,b+y]
