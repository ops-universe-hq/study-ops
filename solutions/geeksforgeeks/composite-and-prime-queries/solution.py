class Solution:
    def count(self, l, r):
        if not hasattr(Solution,'pref'):
            from itertools import accumulate
            n = 1000000
            a = bytearray([1])*(n+1)
            a[0] = a[1] = 0
            for i in range(2,1001):
                if a[i]:
                    a[i*i::i] = bytes((n-i*i)//i+1)
            Solution.pref = list(accumulate(a))
        return r-max(2,l)+1-2*(self.pref[r]-self.pref[l-1])
