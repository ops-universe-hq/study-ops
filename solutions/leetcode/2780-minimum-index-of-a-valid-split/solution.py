class Solution:
    def minimumIndex(self, nums):
        from collections import Counter
        x,total = Counter(nums).most_common(1)[0]
        left = 0
        for i,v in enumerate(nums,1):
            left += v==x
            if 2*left>i and 2*(total-left)>len(nums)-i:
                return i-1
        return -1
