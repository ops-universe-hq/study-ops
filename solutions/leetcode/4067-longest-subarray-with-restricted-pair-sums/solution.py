class Solution:
    def maxSubarray(self, nums):
        left = best = 0
        last = {}
        forbidden = {}
        for i,x in enumerate(nums):
            left = max(left,forbidden.get(x,-1)+1)
            for y,j in last.items():
                if j >= left:
                    for z in (x+y,abs(x-y)):
                        forbidden[z] = max(forbidden.get(z,-1),j)
            last[x] = i
            best = max(best,i-left+1)
        return best
