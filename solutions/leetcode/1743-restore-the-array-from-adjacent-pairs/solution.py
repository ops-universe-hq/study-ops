class Solution:
    def restoreArray(self,adjacentPairs):
        from collections import defaultdict
        g=defaultdict(list)
        for x,y in adjacentPairs:
            g[x].append(y)
            g[y].append(x)
        ans=[next(x for x in g if len(g[x])==1)]
        while len(ans)<len(g):
            for y in g[ans[-1]]:
                if len(ans)==1 or ans[-2]!=y:
                    ans.append(y)
                    break
        return ans
