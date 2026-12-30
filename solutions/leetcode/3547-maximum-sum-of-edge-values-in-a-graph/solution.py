class Solution:
    def maxScore(self,n,edges):
        a = list(range(1,n+1,2))+list(range(n-n%2,0,-2))
        if len(edges)==n: a.append(a[0])
        return sum(x*y for x,y in pairwise(a))
