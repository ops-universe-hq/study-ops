class Solution:
    def maxArea(self,h,w,horizontalCuts,verticalCuts):
        def gap(n,cuts):
            a=[0]+sorted(cuts)+[n]
            return max(b-a for a,b in zip(a,a[1:]))
        return gap(h,horizontalCuts)*gap(w,verticalCuts)%1000000007
