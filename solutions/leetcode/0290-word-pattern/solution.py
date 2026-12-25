class Solution:
 def wordPattern(self,pattern:str,s:str)->bool:
  w=s.split()
  return len(w)==len(pattern) and len(set(zip(pattern,w)))==len(set(pattern))==len(set(w))
