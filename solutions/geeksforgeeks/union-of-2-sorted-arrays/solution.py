class Solution:
    def findUnion(self,a,b):
        from heapq import merge
        out=[]
        for x in merge(a,b):
            if not out or out[-1]!=x: out.append(x)
        return out
