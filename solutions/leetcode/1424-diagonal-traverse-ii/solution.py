class Solution:
    def findDiagonalOrder(self,nums):
        from collections import defaultdict
        groups=defaultdict(list)
        for i,row in enumerate(nums):
            for j,x in enumerate(row): groups[i+j].append(x)
        return [x for k in sorted(groups) for x in reversed(groups[k])]
