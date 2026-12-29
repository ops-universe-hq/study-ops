class Solution:
    def getPrimes(self, n):
        if not hasattr(Solution,'prime'):
            a = bytearray([1])*1000001
            a[0] = a[1] = 0
            for i in range(2,1001):
                if a[i]:
                    a[i*i::i] = bytes((1000000-i*i)//i+1)
            Solution.prime = a
        a = self.prime
        for i in range(2,3 if n%2 else n//2+1):
            if a[i] and a[n-i]:
                return [i,n-i]
        return [-1,-1]
