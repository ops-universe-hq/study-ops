class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        rank={x:i for i,x in enumerate(sorted(score,reverse=True))};names=['Gold Medal','Silver Medal','Bronze Medal']
        return [names[rank[x]] if rank[x]<3 else str(rank[x]+1) for x in score]
