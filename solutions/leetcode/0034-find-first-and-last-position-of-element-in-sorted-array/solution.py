class Solution:
 def searchRange(self,nums:List[int],target:int)->List[int]:
  import bisect
  l=bisect.bisect_left(nums,target);r=bisect.bisect_right(nums,target)-1
  return [l,r] if l<=r and nums[l]==target else [-1,-1]
