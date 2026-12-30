class Solution:
    def superPrimes(self, n):
        from math import isqrt
        a = bytearray([1])*(n+1)
        a[0] = a[1] = 0
        for i in range(2,isqrt(n)+1):
            if a[i]:
                a[i*i::i] = bytes((n-i*i)//i+1)
        ps = [i for i in range(2,n+1) if a[i]]
        return [p for j,p in enumerate(ps,1) if a[j]]
