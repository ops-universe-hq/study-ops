class Solution:
    def countNumbers(self, n):
        from math import isqrt
        from bisect import bisect_right
        m = isqrt(n)
        a = bytearray([1])*(m+1)
        for i in range(2,isqrt(m)+1):
            if a[i]:
                a[i*i::i] = bytes((m-i*i)//i+1)
        ps = [i for i in range(2,m+1) if a[i]]
        ans = 0
        for j,p in enumerate(ps):
            if p*p > m:
                break
            ans += (p**8 <= n) + bisect_right(ps,m//p)-j-1
        return ans
