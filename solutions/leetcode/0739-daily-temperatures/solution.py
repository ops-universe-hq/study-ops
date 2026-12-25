class Solution:
 def dailyTemperatures(self,temperatures:List[int])->List[int]:
  out=[0]*len(temperatures);st=[]
  for i,t in enumerate(temperatures):
   while st and temperatures[st[-1]]<t:j=st.pop();out[j]=i-j
   st.append(i)
  return out
