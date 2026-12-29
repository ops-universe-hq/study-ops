class Solution:
    def distributeCandies(self, n, k):
        out = [0]*k
        i = 0
        while n > 0:
            out[i%k] += min(n,i+1)
            i += 1
            n -= i
        return out
