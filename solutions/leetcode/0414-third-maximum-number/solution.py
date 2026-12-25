class Solution:
    def thirdMax(self, nums):
        from heapq import nlargest
        top = nlargest(3,set(nums))
        return top[-1] if len(top)==3 else top[0]
