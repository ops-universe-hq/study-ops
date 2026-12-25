class Solution:
    def minSteps(self,n):
        d=2
        total=0
        while d*d<=n:
            while n%d==0:
                n//=d
                total+=d
            d+=1
        return total+(n if n>1 else 0)
