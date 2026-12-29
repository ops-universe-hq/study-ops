class Solution:
    def minZeroArray(self, nums, queries):
        bits = [1]*len(nums)
        pending = {i for i,x in enumerate(nums) if x}
        if not pending:
            return 0
        for j,(a,b,v) in enumerate(queries,1):
            for i in range(a,b+1):
                bits[i] |= bits[i]<<v
                if bits[i]>>nums[i]&1:
                    pending.discard(i)
            if not pending:
                return j
        return -1
