class Solution:
    def maxNumber(self, nums1: list[int], nums2: list[int], k: int) -> list[int]:
        def max_single(nums, k):
            drop = len(nums) - k
            out = []
            for num in nums:
                while drop > 0 and out and out[-1] < num:
                    out.pop()
                    drop -= 1
                out.append(num)
            return out[:k]

        def merge(nums1, nums2):
            return [max(nums1, nums2).pop(0) for _ in range(len(nums1) + len(nums2))]

        m, n = len(nums1), len(nums2)
        best = []
        for i in range(max(0, k - n), min(k, m) + 1):
            cand1 = max_single(nums1, i)
            cand2 = max_single(nums2, k - i)
            merged = merge(cand1[:], cand2[:])
            if merged > best:
                best = merged
        return best
