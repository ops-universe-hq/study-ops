class Solution:
    def metaStrings(self, s1, s2):
        if len(s1)!=len(s2):
            return False
        d = [(a,b) for a,b in zip(s1,s2) if a!=b]
        return len(d)==2 and d[0]==d[1][::-1]
