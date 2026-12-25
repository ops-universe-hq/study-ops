class Solution:
    def minimumXORSum(self, nums1, nums2):
        from functools import cache
        @cache
        def dp(mask):
            if not mask:
                return 0
            x = nums1[mask.bit_count()-1]
            return min((x^v)+dp(mask^(1<<j)) for j,v in enumerate(nums2) if mask>>j&1)
        return dp((1<<len(nums1))-1)
