class Solution:
    def canPartitionGrid(self,grid):
        total = sum(map(sum,grid))
        def check(g):
            w = len(g[0])
            seen = set()
            s = 0
            for i,row in enumerate(g[:-1]):
                seen.update(row)
                s += sum(row)
                d = 2*s-total
                if d==0: return True
                if i==0:
                    if w>1 and d in (row[0],row[-1]): return True
                elif w==1:
                    if d in (g[0][0],row[0]): return True
                elif d in seen: return True
            return False
        t = list(zip(*grid))
        return any(check(g) for g in (grid,grid[::-1],t,t[::-1]))
