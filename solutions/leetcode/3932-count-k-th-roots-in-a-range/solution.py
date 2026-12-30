class Solution:
    def countKthRoots(self, l, r, k):
        def count(bound):
            lo, hi = 0, bound+1
            while lo < hi:
                mid = (lo+hi)//2
                if mid**k <= bound:
                    lo = mid+1
                else:
                    hi = mid
            return lo
        return count(r)-count(l-1)
