class Solution:
    def gridIllumination(self, n, lamps, queries):
        from collections import Counter
        active = set(map(tuple,lamps))
        rows,cols,d1,d2 = (Counter() for _ in range(4))
        def add(i,j,v):
            rows[i] += v
            cols[j] += v
            d1[i-j] += v
            d2[i+j] += v
        for x,y in active:
            add(x,y,1)
        ans = []
        for i,j in queries:
            ans.append(int(rows[i]+cols[j]+d1[i-j]+d2[i+j]>0))
            for x in range(i-1,i+2):
                for y in range(j-1,j+2):
                    if (x,y) in active:
                        active.remove((x,y))
                        add(x,y,-1)
        return ans
