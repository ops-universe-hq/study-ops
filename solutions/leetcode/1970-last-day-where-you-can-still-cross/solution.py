class Solution:
    def latestDayToCross(self, row, col, cells):
        n = row*col
        p = list(range(n+2))
        def root(x):
            while p[x]!=x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        active = set()
        for i in reversed(range(n)):
            x,y = cells[i]
            a = (x-1)*col+y-1
            active.add((x,y))
            if x==1:
                p[root(n)] = a
            if x==row:
                p[root(n+1)] = a
            for u,v in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if (u,v) in active:
                    p[root((u-1)*col+v-1)] = a
            if root(n)==root(n+1):
                return i
        return 0
