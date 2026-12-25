class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        from collections import defaultdict
        pos=defaultdict(list)
        for i,c in enumerate(ring):pos[c].append(i)
        n=len(ring);dp={0:0}
        for c in key:
            nxt={}
            for j in pos[c]:
                nxt[j]=min(v+min(abs(i-j),n-abs(i-j))+1 for i,v in dp.items())
            dp=nxt
        return min(dp.values())
