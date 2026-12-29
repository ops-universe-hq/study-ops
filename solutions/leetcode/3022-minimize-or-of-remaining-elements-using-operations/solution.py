class Solution:
    def minOrAfterOperations(self, nums, k):
        mask = ans = 0
        for b in range(29,-1,-1):
            mask |= 1<<b
            cur = mask
            ops = 0
            for x in nums:
                cur &= x
                if cur:
                    ops += 1
                else:
                    cur = mask
            if ops>k:
                ans |= 1<<b
                mask ^= 1<<b
        return ans
