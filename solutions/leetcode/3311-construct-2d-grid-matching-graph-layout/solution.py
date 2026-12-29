class Solution:
    def constructGridLayout(self, n, edges):
        g = [set() for _ in range(n)]
        for x,y in edges:
            g[x].add(y)
            g[y].add(x)
        start = min(range(n),key=lambda v:len(g[v]))
        row = [start]
        seen = {start}
        if len(g[start])>1:
            while True:
                v = min(g[row[-1]]-seen,key=lambda x:len(g[x]))
                row.append(v)
                seen.add(v)
                if len(g[v])==2:
                    break
        ans = [row]
        while len(seen)<n:
            row = [next(iter(g[x]-seen)) for x in row]
            seen.update(row)
            ans.append(row)
        return ans
