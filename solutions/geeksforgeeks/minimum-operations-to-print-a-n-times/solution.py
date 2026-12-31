class Solution:
    def findMinOperation(self, n):
        ans = 0
        i = 2
        while i*i<=n:
            while n%i==0:
                ans += i
                n //= i
            i += 1
        return ans+(n if n>1 else 0)
