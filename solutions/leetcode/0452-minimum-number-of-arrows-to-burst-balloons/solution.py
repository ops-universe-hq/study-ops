class Solution:
    def findMinArrowShots(self,points):
        last=-float('inf')
        count=0
        for a,b in sorted(points,key=lambda p:p[1]):
            if a>last:
                count+=1
                last=b
        return count
