class Solution:
    def eraseOverlapIntervals(self,intervals):
        end=-float('inf')
        ans=0
        for a,b in sorted(intervals,key=lambda x:x[1]):
            if a<end: ans+=1
            else: end=b
        return ans
