class Solution:
    def consecutiveNumbersSum(self, n):
        ans = 0
        i = 1
        while n>0:
            ans += n%i==0
            n -= i
            i += 1
        return ans
