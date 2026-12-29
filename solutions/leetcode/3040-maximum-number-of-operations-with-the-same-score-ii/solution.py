class Solution:
    def maxOperations(self, nums):
        n = len(nums)
        def solve(target):
            starts = {0}
            for step in range(n//2):
                nxt = set()
                for l in starts:
                    r = l+n-2*step-1
                    if nums[l]+nums[l+1]==target:
                        nxt.add(l+2)
                    if nums[l]+nums[r]==target:
                        nxt.add(l+1)
                    if nums[r]+nums[r-1]==target:
                        nxt.add(l)
                if not nxt:
                    return step
                starts = nxt
            return n//2
        return max(map(solve,{nums[0]+nums[1],nums[0]+nums[-1],nums[-2]+nums[-1]}))
