class Solution:
    def findMinDifference(self,timePoints):
        a=sorted(int(x[:2])*60+int(x[3:]) for x in timePoints)
        a.append(a[0]+1440)
        return min(y-x for x,y in zip(a,a[1:]))
