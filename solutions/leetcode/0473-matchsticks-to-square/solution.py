class Solution:
    def makesquare(self,matchsticks):
        total=sum(matchsticks)
        if total%4: return False
        target=total//4
        matchsticks.sort(reverse=True)
        sides=[0]*4
        def dfs(i):
            if i==len(matchsticks): return True
            x=matchsticks[i]
            seen=set()
            for j,v in enumerate(sides):
                if v in seen or x+v>target: continue
                seen.add(v)
                sides[j]+=x
                if dfs(i+1): return True
                sides[j]-=x
            return False
        return dfs(0)
