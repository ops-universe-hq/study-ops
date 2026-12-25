class Solution:
    def longestSquareStreak(self, nums: list[int]) -> int:
        unique_nums = set(nums)
        sorted_nums = sorted(list(unique_nums))

        streak_lengths = {}
        max_streak = -1

        for num in sorted_nums:
            root = int(num ** 0.5)
            if root * root == num and root in streak_lengths:
                streak_lengths[num] = streak_lengths[root] + 1
                max_streak = max(max_streak, streak_lengths[num])
            else:
                streak_lengths[num] = 1

        return max_streak
