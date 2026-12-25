class Solution:
 def combinationSum2(self,candidates:List[int],target:int)->List[List[int]]:
  candidates.sort();out=[];path=[]
  def f(i,left):
   if left==0:out.append(path.copy());return
   for j in range(i,len(candidates)):
    if j>i and candidates[j]==candidates[j-1]:continue
    if candidates[j]>left:break
    path.append(candidates[j]);f(j+1,left-candidates[j]);path.pop()
  f(0,target);return out
