class Solution:
    def maxDivScore(self, nums: list[int], divisors: list[int]) -> int:
        max_score = -1
        best_divisor = float('inf')

        for d in divisors:
            score = sum(1 for x in nums if x % d == 0)
            if score > max_score:
                max_score = score
                best_divisor = d
            elif score == max_score:
                if d < best_divisor:
                    best_divisor = d

        return best_divisor
