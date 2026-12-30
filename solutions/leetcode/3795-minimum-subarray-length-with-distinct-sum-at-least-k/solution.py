class Solution:
    def minLength(self, nums, k):
        from collections import Counter
        counts = Counter()
        left = total = 0
        best = len(nums)+1
        for i,x in enumerate(nums):
            if not counts[x]:
                total += x
            counts[x] += 1
            while total>=k:
                best = min(best,i-left+1)
                y = nums[left]
                counts[y] -= 1
                if not counts[y]:
                    total -= y
                left += 1
        return best if best<=len(nums) else -1
