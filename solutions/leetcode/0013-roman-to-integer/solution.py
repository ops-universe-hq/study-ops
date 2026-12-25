class Solution:
 def romanToInt(self, s: str) -> int:
  v={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
  return sum(-v[c] if i+1<len(s) and v[c]<v[s[i+1]] else v[c] for i,c in enumerate(s))
