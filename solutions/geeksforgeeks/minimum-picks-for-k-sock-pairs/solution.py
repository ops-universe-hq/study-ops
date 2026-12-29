class Solution:
    def findMinPicks(self, count, k):
        if sum(x//2 for x in count) < k:
            return -1
        extra = sum((x-1)//2 for x in count)
        return len(count)+k+min(k-1,extra)
