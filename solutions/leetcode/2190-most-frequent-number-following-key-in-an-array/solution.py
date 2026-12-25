class Solution:
    def mostFrequent(self, nums: list[int], key: int) -> int:
        from collections import defaultdict

        counts = defaultdict(int)
        for i in range(len(nums) - 1):
            if nums[i] == key:
                counts[nums[i + 1]] += 1

        max_target = -1
        max_count = -1
        for target, count in counts.items():
            if count > max_count:
                max_count = count
                max_target = target

        return max_target
