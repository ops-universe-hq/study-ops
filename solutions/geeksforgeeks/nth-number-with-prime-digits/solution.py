class Solution:
    def primeDigits(self, n):
        ans = 0
        place = 1
        while n:
            n,r = divmod(n-1,4)
            ans += (2,3,5,7)[r]*place
            place *= 10
        return ans
