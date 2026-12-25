from typing import List

class Solution:
    def minBitwiseArray(self, nums: List[int]) -> List[int]:
        ans = []
        for x in nums:
            if x == 2:
                ans.append(-1)
                continue

            found = -1
            # Since nums[i] <= 1000, x is very small, we can just check all values from 0 to x
            for v in range(x):
                if (v | (v + 1)) == x:
                    found = v
                    break
            ans.append(found)
        return ans
