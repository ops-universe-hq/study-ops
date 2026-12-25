class Solution:
 def multiply(self,num1:str,num2:str)->str:
  if num1=='0' or num2=='0':return '0'
  a=list(map(int,num1[::-1]));b=list(map(int,num2[::-1]));res=[0]*(len(a)+len(b))
  for i,x in enumerate(a):
   for j,y in enumerate(b):res[i+j]+=x*y
  for i in range(len(res)-1):res[i+1]+=res[i]//10;res[i]%=10
  while len(res)>1 and res[-1]==0:res.pop()
  return ''.join(map(str,res[::-1]))
