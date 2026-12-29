class Solution:
    def minimumTime(self, time, totalTrips):
        lo,hi = 1,min(time)*totalTrips
        while lo<hi:
            mid = (lo+hi)//2
            if sum(mid//x for x in time)>=totalTrips:
                hi = mid
            else:
                lo = mid+1
        return lo
