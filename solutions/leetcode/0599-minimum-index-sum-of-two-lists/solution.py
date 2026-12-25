class Solution:
    def findRestaurant(self, list1, list2):
        idx = {v:i for i,v in enumerate(list1)}
        sums = {v:i+idx[v] for i,v in enumerate(list2) if v in idx}
        best = min(sums.values())
        return [v for v in sums if sums[v]==best]
