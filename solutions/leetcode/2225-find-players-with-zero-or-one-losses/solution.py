class Solution:
    def findWinners(self, matches: list[list[int]]) -> list[list[int]]:
        from collections import Counter
        losses=Counter();players=set()
        for w,l in matches:players.add(w);players.add(l);losses[l]+=1
        return [sorted(x for x in players if losses[x]==0),sorted(x for x in players if losses[x]==1)]
