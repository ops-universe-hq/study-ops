class Solution:
    def maximumWidth(self,planks):
        freq=Counter(planks)
        scores=freq.copy()
        for x,c in freq.items(): scores[2*x]+=c//2
        for (x,a),(y,b) in combinations(freq.items(),2):
            scores[x+y]+=min(a,b)
        return max(scores.values())
