class Solution:
    def maxTotal(self, value, limit):
        from collections import defaultdict
        groups = defaultdict(list)
        for x,l in zip(value,limit):
            groups[l].append(x)
        return sum(sum(sorted(row,reverse=True)[:l]) for l,row in groups.items())
