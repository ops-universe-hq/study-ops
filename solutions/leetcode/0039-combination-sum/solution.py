class Solution:
 def combinationSum(self,candidates:List[int],target:int)->List[List[int]]:
  out=[];path=[];candidates.sort()
  def f(i,left):
   if left==0:out.append(path.copy());return
   for j in range(i,len(candidates)):
    x=candidates[j]
    if x>left:break
    path.append(x);f(j,left-x);path.pop()
  f(0,target);return out
