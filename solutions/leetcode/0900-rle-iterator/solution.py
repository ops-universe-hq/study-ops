class RLEIterator:
    def __init__(self,encoding):
        self.a=encoding
        self.i=0
    def next(self,n):
        while self.i<len(self.a):
            if self.a[self.i]>=n:
                self.a[self.i]-=n
                return self.a[self.i+1]
            n-=self.a[self.i]
            self.i+=2
        return -1
