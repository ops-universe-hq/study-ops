class Solution:
    def judgePoint24(self, cards: List[int]) -> bool:
        def dfs(a):
            if len(a)==1:return abs(a[0]-24)<1e-6
            for i in range(len(a)):
                for j in range(i+1,len(a)):
                    x,y=a[i],a[j];rest=[a[k] for k in range(len(a)) if k not in (i,j)]
                    vals=[x+y,x-y,y-x,x*y]
                    if abs(y)>1e-9:vals.append(x/y)
                    if abs(x)>1e-9:vals.append(y/x)
                    if any(dfs(rest+[v]) for v in vals):return True
            return False
        return dfs([float(x) for x in cards])
