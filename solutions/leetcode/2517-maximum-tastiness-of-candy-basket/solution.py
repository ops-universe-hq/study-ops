class Solution:
    def maximumTastiness(self, price, k):
        price.sort()
        lo,hi = 0,(price[-1]-price[0])//(k-1)
        while lo<hi:
            mid = (lo+hi+1)//2
            count = 1
            last = price[0]
            for x in price[1:]:
                if x-last>=mid:
                    count += 1
                    last = x
            if count>=k:
                lo = mid
            else:
                hi = mid-1
        return lo
