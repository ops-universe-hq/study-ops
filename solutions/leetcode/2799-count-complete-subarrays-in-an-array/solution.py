class Solution:
    def countCompleteSubarrays(self, nums):
        from collections import Counter
        k = len(set(nums))
        freq = Counter()
        left = ans = 0
        for x in nums:
            freq[x] += 1
            while len(freq)==k:
                y = nums[left]
                freq[y] -= 1
                if not freq[y]:
                    del freq[y]
                left += 1
            ans += left
        return ans
