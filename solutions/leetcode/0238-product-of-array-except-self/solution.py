class Solution:
 def productExceptSelf(self,nums:List[int])->List[int]:
  out=[1]*len(nums);p=1
  for i,x in enumerate(nums):out[i]=p;p*=x
  p=1
  for i in range(len(nums)-1,-1,-1):out[i]*=p;p*=nums[i]
  return out
