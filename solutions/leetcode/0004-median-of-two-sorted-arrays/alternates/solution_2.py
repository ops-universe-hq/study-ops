class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        half = (m + n + 1) // 2
        lo, hi = 0, m
        while lo <= hi:
            i = (lo + hi) // 2
            j = half - i
            if i < m and j > 0 and nums2[j - 1] > nums1[i]:
                lo = i + 1
            elif i > 0 and j < n and nums1[i - 1] > nums2[j]:
                hi = i - 1
            else:
                left = max(nums1[i - 1] if i else float("-inf"), nums2[j - 1] if j else float("-inf"))
                if (m + n) % 2:
                    return float(left)
                right = min(nums1[i] if i < m else float("inf"), nums2[j] if j < n else float("inf"))
                return (left + right) / 2
        raise ValueError("Inputs must be sorted arrays with at least one element total.")
