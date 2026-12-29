class Solution:
    def maxUniqueSplit(self,s):
        used=set()
        best=0
        def dfs(i):
            nonlocal best
            if len(used)+len(s)-i<=best: return
            if i==len(s): best=len(used)
            for j in range(i+1,len(s)+1):
                x=s[i:j]
                if x in used: continue
                used.add(x)
                dfs(j)
                used.remove(x)
        dfs(0)
        return best
