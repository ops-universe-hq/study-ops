import bisect
import math

class Solution:
    def kthSmallestProduct(self, nums1: list[int], nums2: list[int], k: int) -> int:
        def count_products(x: int) -> int:
            cnt = 0
            n2 = len(nums2)
            for u in nums1:
                if u > 0:
                    # u * v <= x  =>  v <= x / u
                    limit = x // u if x >= 0 else -((-x + u - 1) // u) # floor(x / u)
                    # Actually, in Python x // u is already floor division for all integers.
                    limit = x // u
                    idx = bisect.bisect_right(nums2, limit)
                    cnt += idx
                elif u < 0:
                    # u * v <= x  =>  v >= x / u (since u < 0, inequality flips)
                    # We need the number of elements in nums2 >= ceil(x / u)
                    # Since u < 0, x / u can be computed via math.ceil or integer arithmetic.
                    # To avoid float issues entirely:
                    # u * v <= x with u < 0. Let B = -u > 0.
                    # -B * v <= x  =>  B * v >= -x  =>  v >= (-x) / B
                    # So we need v >= ceil((-x) / B).
                    # ceil(A / B) for B > 0 can be computed as (A + B - 1) // B when A >= 0.
                    # Here A = -x. If x <= 0, -x >= 0.
                    # Wait, what if x > 0 and u < 0? Then x / u < 0, so ceil(x / u) is negative.
                    # Let's just use math.ceil(x / u) which is extremely fast and precise enough for numbers up to 10^5.
                    threshold = math.ceil(x / u)
                    idx = bisect.bisect_left(nums2, threshold)
                    cnt += n2 - idx
                else:
                    if x >= 0:
                        cnt += n2
            return cnt

        low = -10**10
        high = 10**10
        ans = high

        while low <= high:
            mid = (low + high) // 2
            if count_products(mid) >= k:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return ans
