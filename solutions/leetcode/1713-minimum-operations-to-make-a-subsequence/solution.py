class Solution:
    def minOperations(self, target, arr):
        from bisect import bisect_left
        pos = {x:i for i,x in enumerate(target)}
        tails = []
        for x in arr:
            if x in pos:
                i = bisect_left(tails,pos[x])
                tails[i:i+1] = [pos[x]]
        return len(target)-len(tails)
