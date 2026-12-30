class Solution:
    def minOperations(self, s):
        n = len(s)
        z = [0]*(n//2+1)
        l = r = 0
        best = 1
        for i in range(1,n//2+1):
            if i<r:
                z[i] = min(r-i,z[i-l])
            while i+z[i]<n and s[z[i]]==s[i+z[i]]:
                z[i] += 1
            if i+z[i]>r:
                l,r = i,i+z[i]
            if z[i]>=i:
                best = i
        return n-best+1
