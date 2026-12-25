class Solution:
    def minOperations(self, nums1: list[int], nums2: list[int], k: int) -> int:
        n = len(nums1)
        if k == 0:
            return 0 if nums1 == nums2 else -1

        total_diff = 0
        ops = 0

        for a, b in zip(nums1, nums2):
            diff = a - b
            if diff % k != 0:
                return -1
            total_diff += diff
            if diff > 0:
                ops += diff // k

        if total_diff != 0:
            return -1

        return ops
