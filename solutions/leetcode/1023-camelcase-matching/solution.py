class Solution:
    def camelMatch(self,queries,pattern):
        def match(s):
            i=0
            for c in s:
                if i<len(pattern) and c==pattern[i]: i+=1
                elif c.isupper(): return False
            return i==len(pattern)
        return list(map(match,queries))
