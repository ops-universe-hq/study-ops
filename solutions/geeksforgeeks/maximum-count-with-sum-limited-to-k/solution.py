class Solution:
    def toyCount(self, arr: list[int], k: int) -> int:
        arr.sort()
        count = 0
        current_sum = 0
        for cost in arr:
            if current_sum + cost <= k:
                current_sum += cost
                count += 1
            else:
                break
        return count
