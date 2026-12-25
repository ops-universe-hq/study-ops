class Solution:
 def findDuplicate(self,nums:List[int])->int:
  a=b=nums[0]
  while True:
   a=nums[a];b=nums[nums[b]]
   if a==b:break
  a=nums[0]
  while a!=b:a=nums[a];b=nums[b]
  return a
