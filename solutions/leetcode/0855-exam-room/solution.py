class ExamRoom:
    def __init__(self,n):
        self.n=n
        self.a=[]
    def seat(self):
        from bisect import insort
        a=self.a
        pos=0
        if a:
            best=a[0]
            for l,r in zip(a,a[1:]):
                d=(r-l)//2
                if d>best: best,pos=d,l+d
            if self.n-1-a[-1]>best: pos=self.n-1
        insort(a,pos)
        return pos
    def leave(self,p):
        self.a.remove(p)
