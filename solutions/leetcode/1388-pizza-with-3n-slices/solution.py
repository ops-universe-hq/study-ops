class Solution:
    def maxSizeSlices(self, slices):
        k = len(slices)//3
        def solve(a):
            prev = cur = [0]*(k+1)
            for x in a:
                nxt = [0]+[max(cur[i],prev[i-1]+x) for i in range(1,k+1)]
                prev,cur = cur,nxt
            return cur[k]
        return max(solve(slices[1:]),solve(slices[:-1]))
