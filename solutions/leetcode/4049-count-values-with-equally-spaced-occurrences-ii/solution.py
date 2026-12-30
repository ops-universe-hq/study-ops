class Solution:
    def countSpecialIntegers(self, nums):
        from collections import defaultdict
        indices = defaultdict(list)
        for i,x in enumerate(nums):
            indices[x].append(i)
        return sum(len(a)>=3 and all(a[i]-a[i-1]==a[1]-a[0] for i in range(2,len(a))) for a in indices.values())
