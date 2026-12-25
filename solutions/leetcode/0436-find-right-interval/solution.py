class Solution:
    def findRightInterval(self, intervals):
        from bisect import bisect_left
        starts=sorted((x,i) for i,(x,y) in enumerate(intervals))
        ans=[]
        for x,y in intervals:
            i=bisect_left(starts,(y,))
            ans.append(starts[i][1] if i<len(starts) else -1)
        return ans
