class Solution:
    def countOccurrences(self, s, n, c):
        q,r = divmod(n,len(s))
        return q*s.count(c)+s[:r].count(c)
