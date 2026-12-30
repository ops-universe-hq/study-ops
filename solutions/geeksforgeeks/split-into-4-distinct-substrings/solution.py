class Solution:
    def isPossible(self, s):
        if len(s)>=10:
            return True
        from itertools import combinations
        return any(len({s[:i],s[i:j],s[j:k],s[k:]})==4 for i,j,k in combinations(range(1,len(s)),3))
