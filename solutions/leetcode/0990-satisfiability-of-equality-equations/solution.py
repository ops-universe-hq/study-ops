class Solution:
    def equationsPossible(self,equations):
        p={}
        def find(x):
            p.setdefault(x,x)
            if x!=p[x]: p[x]=find(p[x])
            return p[x]
        for a,op,_,b in equations:
            if op=='=': p[find(a)]=find(b)
        return all(find(a)!=find(b) for a,op,_,b in equations if op=='!')
