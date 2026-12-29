class Solution:
    def removeCoveredIntervals(self,intervals):
        end=-1
        count=0
        for a,b in sorted(intervals,key=lambda x:(x[0],-x[1])):
            if b>end:
                count+=1
                end=b
        return count
