class Solution:
    def isPrintable(self, targetGrid):
        from collections import defaultdict
        cells = defaultdict(list)
        for i,row in enumerate(targetGrid):
            for j,c in enumerate(row):
                cells[c].append((i,j))
        deps = {}
        for c,pts in cells.items():
            x,y = zip(*pts)
            deps[c] = set()
            for i in range(min(x),max(x)+1):
                deps[c].update(targetGrid[i][min(y):max(y)+1])
            deps[c].discard(c)
        while deps:
            ready = {x for x,v in deps.items() if not v}
            if not ready:
                return False
            deps = {x:v-ready for x,v in deps.items() if v}
        return True
