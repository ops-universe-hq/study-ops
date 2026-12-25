class Solution:
    def minTaps(self, n: int, ranges: list[int]) -> int:
        reach=[0]*(n+1)
        for i,r in enumerate(ranges):
            l=max(0,i-r); reach[l]=max(reach[l],min(n,i+r))
        taps=end=far=0
        for i in range(n):
            far=max(far,reach[i])
            if i==end:
                if far<=i:return -1
                taps+=1;end=far
        return taps
