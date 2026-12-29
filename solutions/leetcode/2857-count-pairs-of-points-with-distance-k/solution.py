class Solution:
    def countPairs(self, coordinates, k):
        seen = {}
        total = 0
        for x,y in coordinates:
            for d in range(k+1):
                total += seen.get((x^d,y^(k-d)),0)
            seen[x,y] = seen.get((x,y),0)+1
        return total
