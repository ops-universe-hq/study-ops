class Solution:
    def minOperations(self,s,k):
        n=len(s)
        z=s.count('0')
        for t in range(2*n+1):
            if t*k<z or (t*k-z)%2: continue
            if t*(n-k)>=(n-z if t%2 else z):
                return t
        return -1
