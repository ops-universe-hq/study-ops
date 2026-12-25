class Solution:
    def wiggleSort(self,nums):
        a=sorted(nums)
        m=(len(a)+1)//2
        nums[::2]=a[:m][::-1]
        nums[1::2]=a[m:][::-1]
