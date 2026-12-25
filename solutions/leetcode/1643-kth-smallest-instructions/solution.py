class Solution:
    def kthSmallestPath(self, destination, k):
        from math import comb
        v,h = destination
        ans = ''
        while v and h:
            ways = comb(v+h-1,v)
            if k<=ways:
                ans += 'H'
                h -= 1
            else:
                k -= ways
                v -= 1
                ans += 'V'
        return ans+'H'*h+'V'*v
