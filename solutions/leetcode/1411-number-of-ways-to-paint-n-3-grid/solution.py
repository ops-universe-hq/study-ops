class Solution:
    def numOfWays(self, n):
        a = b = 6
        m = 1000000007
        for _ in range(n-1):
            a,b = (3*a+2*b)%m,(2*a+2*b)%m
        return (a+b)%m
