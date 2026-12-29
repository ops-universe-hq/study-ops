class Solution:
    def minSizeSubarray(self, nums, target):
        rounds,rem = divmod(target,sum(nums))
        n = len(nums)
        if not rem:
            return rounds*n
        left = total = 0
        best = n+1
        for i,x in enumerate(nums*2):
            total += x
            while total>rem:
                total -= nums[left%n]
                left += 1
            if total==rem:
                best = min(best,i-left+1)
        return rounds*n+best if best<=n else -1
