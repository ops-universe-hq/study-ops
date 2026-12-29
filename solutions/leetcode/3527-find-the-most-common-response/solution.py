class Solution:
    def findCommonResponse(self, responses):
        from collections import Counter
        counts = Counter(x for row in responses for x in set(row))
        return min(counts,key=lambda x:(-counts[x],x))
