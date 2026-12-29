class Solution:
    def minSpeedOnTime(self,dist,hour):
        if len(dist)-1>=hour: return -1
        l,r=1,10000000
        target=round(100*hour)
        while l<r:
            m=(l+r)//2
            t=sum((d+m-1)//m for d in dist[:-1])
            if 100*(t*m+dist[-1])<=target*m: r=m
            else: l=m+1
        return l
