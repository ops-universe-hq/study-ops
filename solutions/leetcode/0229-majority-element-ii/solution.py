class Solution:
    def majorityElement(self,nums):
        from collections import Counter
        return [x for x,c in Counter(nums).items() if c>len(nums)//3]
