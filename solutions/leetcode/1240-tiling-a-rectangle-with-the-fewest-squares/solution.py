class Solution:
    def tilingRectangle(self, n, m):
        n,m = sorted((n,m))
        best = n*m
        seen = {}
        def dfs(h,count):
            nonlocal best
            if count>=best or seen.get(h,best)<=count:
                return
            seen[h] = count
            low = min(h)
            if low==m:
                best = count
                return
            i = h.index(low)
            k = 1
            while i+k<n and h[i+k]==low and low+k<m:
                k += 1
            for size in range(k,0,-1):
                dfs(h[:i]+(low+size,)*size+h[i+size:],count+1)
        dfs((0,)*n,0)
        return best
