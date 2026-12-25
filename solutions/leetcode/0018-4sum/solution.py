class Solution:
 def fourSum(self,nums:List[int],target:int)->List[List[int]]:
  nums.sort();n=len(nums);out=[]
  for i in range(n-3):
   if i and nums[i]==nums[i-1]:continue
   for j in range(i+1,n-2):
    if j>i+1 and nums[j]==nums[j-1]:continue
    l=j+1;r=n-1
    while l<r:
     x=nums[i]+nums[j]+nums[l]+nums[r]
     if x==target:
      out.append([nums[i],nums[j],nums[l],nums[r]]);a=nums[l];b=nums[r]
      while l<r and nums[l]==a:l+=1
      while l<r and nums[r]==b:r-=1
     elif x<target:l+=1
     else:r-=1
  return out
