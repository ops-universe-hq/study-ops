from typing import List

class Solution:
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:
        if k == 0:
            return 1

        n = len(nums)
        bits = [0] * 32
        val = 0

        def add(x):
            nonlocal val
            val |= x
            for i in range(32):
                if (x >> i) & 1:
                    bits[i] += 1

        def remove(x):
            nonlocal val
            for i in range(32):
                if (x >> i) & 1:
                    bits[i] -= 1
                    if bits[i] == 0:
                        val &= ~(1 << i)

        ans = float('inf')
        left = 0

        for right in range(n):
            add(nums[right])
            while left <= right and val >= k:
                ans = min(ans, right - left + 1)
                remove(nums[left])
                left += 1

        return ans if ans != float('inf') else -1
