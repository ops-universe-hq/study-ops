class Solution:
    def sortedCount(self, mat):
        return sum(all(a<b for a,b in zip(r,r[1:])) or all(a>b for a,b in zip(r,r[1:])) for r in mat)
