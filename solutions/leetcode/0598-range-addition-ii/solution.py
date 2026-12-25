class Solution:
    def maxCount(self, m, n, ops):
        for a,b in ops:
            m,n = min(m,a),min(n,b)
        return m*n
