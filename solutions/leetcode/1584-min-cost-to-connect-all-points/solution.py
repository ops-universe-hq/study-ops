class Solution:
    def minCostConnectPoints(self, points):
        n=len(points)
        cost=[10**12]*n
        cost[0]=ans=0
        left=set(range(n))
        while left:
            i=min(left,key=cost.__getitem__)
            left.remove(i)
            ans+=cost[i]
            x,y=points[i]
            for j in left:
                a,b=points[j]
                cost[j]=min(cost[j],abs(x-a)+abs(y-b))
        return ans
