class Solution:
    def maximumElementAfterDecrementingAndRearranging(self,arr):
        v=0
        for x in sorted(arr): v=min(v+1,x)
        return v
