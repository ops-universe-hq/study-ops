class Solution:
    def findMaximumNumber(self, k, x):
        def price(n):
            total = 0
            for i in range(x-1,n.bit_length(),x):
                half = 1<<i
                cycles,rem = divmod(n+1,2*half)
                total += cycles*half+max(0,rem-half)
            return total
        lo,hi = 0,(k+1)<<x
        while lo+1<hi:
            mid = (lo+hi)//2
            if price(mid)<=k:
                lo = mid
            else:
                hi = mid
        return lo
