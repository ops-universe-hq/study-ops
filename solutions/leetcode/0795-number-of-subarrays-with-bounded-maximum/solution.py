class Solution:
    def numSubarrayBoundedMax(self,nums,left,right):
        bad=good=-1
        total=0
        for i,x in enumerate(nums):
            if x>right: bad=i
            if x>=left: good=i
            total+=good-bad
        return total
