class Solution:
    def corpFlightBookings(self,bookings,n):
        from itertools import accumulate
        a=[0]*(n+1)
        for l,r,k in bookings:
            a[l-1]+=k
            a[r]-=k
        return list(accumulate(a[:-1]))
