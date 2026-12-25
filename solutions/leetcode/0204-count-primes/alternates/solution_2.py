class Solution:
 def countPrimes(self,n:int)->int:
  if n<3:return 0
  a=[True]*n;a[0]=a[1]=False
  for i in range(2,int(n**0.5)+1):
   if a[i]:a[i*i:n:i]=[False]*len(a[i*i:n:i])
  return sum(a)
