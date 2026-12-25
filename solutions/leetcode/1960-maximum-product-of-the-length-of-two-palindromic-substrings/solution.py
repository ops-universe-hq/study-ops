class Solution:
    def maxProduct(self, s):
        def prefix(s):
            n = len(s)
            rad = [0]*n
            best = [1]*n
            l,r = 0,-1
            for i in range(n):
                k = 1 if i>r else min(rad[l+r-i],r-i+1)
                while i>=k and i+k<n and s[i-k]==s[i+k]:
                    k += 1
                rad[i] = k
                if i+k-1>r:
                    l,r = i-k+1,i+k-1
                j = i+k-1
                best[j] = max(best[j],2*k-1)
            for i in range(n-2,-1,-1):
                best[i] = max(best[i],best[i+1]-2)
            for i in range(1,n):
                best[i] = max(best[i],best[i-1])
            return best
        a,b = prefix(s),prefix(s[::-1])
        return max(x*y for x,y in zip(a,b[-2::-1]))
