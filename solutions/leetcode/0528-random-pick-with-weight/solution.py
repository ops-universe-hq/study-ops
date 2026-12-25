class Solution:
    def __init__(self,w):
        from itertools import accumulate
        self.p=list(accumulate(w))
    def pickIndex(self):
        import bisect,random
        return bisect.bisect_right(self.p,random.randrange(self.p[-1]))
