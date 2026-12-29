class Solution:
    def maxStarSum(self, vals, edges, k):
        neighbors = [[] for _ in vals]
        for a,b in edges:
            if vals[b]>0:
                neighbors[a].append(vals[b])
            if vals[a]>0:
                neighbors[b].append(vals[a])
        return max(x+sum(sorted(row,reverse=True)[:k]) for x,row in zip(vals,neighbors))
