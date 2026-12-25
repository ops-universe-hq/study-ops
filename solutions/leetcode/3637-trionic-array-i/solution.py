from typing import List

class Solution:
    def isTrionic(self, nums: List[int]) -> bool:
        n = len(nums)
        if n < 4:
            return False

        for p in range(1, n - 2):
            # Check nums[0...p] is strictly increasing
            inc1 = True
            for i in range(p):
                if nums[i] >= nums[i + 1]:
                    inc1 = False
                    break
            if not inc1:
                continue

            for q in range(p + 1, n - 1):
                # Check nums[p...q] is strictly decreasing
                dec = True
                for i in range(p, q):
                    if nums[i] <= nums[i + 1]:
                        dec = False
                        break
                if not dec:
                    continue

                # Check nums[q...n-1] is strictly increasing
                inc2 = True
                for i in range(q, n - 1):
                    if nums[i] >= nums[i + 1]:
                        inc2 = False
                        break
                if inc2:
                    return True

        return False
