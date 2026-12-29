class Solution:
    def canMakePaliQueries(self,s,queries):
        bits=[0]
        for c in s: bits.append(bits[-1]^(1<<(ord(c)-97)))
        return [(bits[r+1]^bits[l]).bit_count()//2<=k for l,r,k in queries]
