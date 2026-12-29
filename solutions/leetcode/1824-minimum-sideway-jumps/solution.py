class Solution:
    def minSideJumps(self,obstacles):
        d=[1,0,1]
        for x in obstacles:
            if x: d[x-1]=float('inf')
            v=min(d)+1
            for i in range(3):
                if i+1!=x: d[i]=min(d[i],v)
        return min(d)
