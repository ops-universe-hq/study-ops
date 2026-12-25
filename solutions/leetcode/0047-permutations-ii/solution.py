class Solution:
 def permuteUnique(self,nums:List[int])->List[List[int]]:
  nums.sort();out=[];used=[False]*len(nums);path=[]
  def f():
   if len(path)==len(nums):out.append(path.copy());return
   for i,x in enumerate(nums):
    if used[i] or (i and nums[i]==nums[i-1] and not used[i-1]):continue
    used[i]=True;path.append(x);f();path.pop();used[i]=False
  f();return out
