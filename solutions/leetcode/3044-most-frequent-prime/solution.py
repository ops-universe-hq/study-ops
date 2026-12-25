from typing import List
from collections import Counter
class Solution:
    def mostFrequentPrime(self, mat: List[List[int]]) -> int:
        m,n=len(mat),len(mat[0]); counts=Counter()
        dirs=[(a,b) for a in (-1,0,1) for b in (-1,0,1) if a or b]
        def prime(v):
            if v<2:return False
            d=2
            while d*d<=v:
                if v%d==0:return False
                d+=1
            return True
        for i in range(m):
            for j in range(n):
                for di,dj in dirs:
                    x,y=i,j; v=0
                    while 0<=x<m and 0<=y<n:
                        v=v*10+mat[x][y]
                        if v>10 and prime(v): counts[v]+=1
                        x+=di; y+=dj
        return max(counts,key=lambda v:(counts[v],v)) if counts else -1
