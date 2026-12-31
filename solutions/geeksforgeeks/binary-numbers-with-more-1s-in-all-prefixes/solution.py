class Solution:
    def nBitBinary(self, n):
        out = []
        def dfs(s,k):
            if len(s)==n:
                out.append(s)
                return
            dfs(s+'1',k+1)
            if k:
                dfs(s+'0',k-1)
        dfs('',0)
        return out
