class Solution:
    def findValidSplit(self, nums: list[int]) -> int:
        n = len(nums)
        first_occurrence = {}
        last_occurrence = {}

        # Helper to factorize a number and record first/last indices
        for idx, x in enumerate(nums):
            temp = x
            d = 2
            while d * d <= temp:
                if temp % d == 0:
                    if d not in first_occurrence:
                        first_occurrence[d] = idx
                    last_occurrence[d] = idx
                    while temp % d == 0:
                        temp //= d
                d += 1
            if temp > 1:
                if temp not in first_occurrence:
                    first_occurrence[temp] = idx
                last_occurrence[temp] = idx

        # Find the maximum last occurrence for any prime factor
        max_reach = [0] * n
        for prime, first_idx in first_occurrence.items():
            last_idx = last_occurrence[prime]
            max_reach[first_idx] = max(max_reach[first_idx], last_idx)

        current_max = 0
        for i in range(n - 1):
            current_max = max(current_max, max_reach[i])
            if current_max <= i:
                return i

        return -1
