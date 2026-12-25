class Solution:
    def getPermutation(self, n, k):
        from math import factorial
        digits = list(map(str,range(1,n+1)))
        k -= 1
        result = ''
        for i in reversed(range(n)):
            j,k = divmod(k,factorial(i))
            result += digits.pop(j)
        return result
