class Solution:
 def isHappy(self,n:int)->bool:
  def f(x):return sum(int(c)**2 for c in str(x))
  seen=set()
  while n!=1 and n not in seen:seen.add(n);n=f(n)
  return n==1
