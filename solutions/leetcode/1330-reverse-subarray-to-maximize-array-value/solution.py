class Solution:
    def maxValueAfterReverse(self, nums):
        if len(nums)<2:
            return 0
        base = gain = 0
        lo,hi = float('inf'),-float('inf')
        for a,b in zip(nums,nums[1:]):
            d = abs(a-b)
            base += d
            gain = max(gain,abs(nums[0]-b)-d,abs(nums[-1]-a)-d)
            lo = min(lo,max(a,b))
            hi = max(hi,min(a,b))
        return base+max(gain,2*(hi-lo))
