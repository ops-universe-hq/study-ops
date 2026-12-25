class Solution:
 def threeSum(self,nums:List[int])->List[List[int]]:
  nums.sort();out=[]
  for i in range(len(nums)-2):
   if i and nums[i]==nums[i-1]:continue
   l=i+1;r=len(nums)-1
   while l<r:
    x=nums[i]+nums[l]+nums[r]
    if x==0:
     out.append([nums[i],nums[l],nums[r]]);a=nums[l];b=nums[r]
     while l<r and nums[l]==a:l+=1
     while l<r and nums[r]==b:r-=1
    elif x<0:l+=1
    else:r-=1
  return out
