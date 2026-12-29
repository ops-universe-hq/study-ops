class Solution:
    def twoCitySchedCost(self,costs):
        costs.sort(key=lambda p:p[0]-p[1])
        n=len(costs)//2
        return sum(a if i<n else b for i,(a,b) in enumerate(costs))
