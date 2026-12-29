class Solution:
    def xorQueries(self,arr,queries):
        p=[0]
        for x in arr: p.append(p[-1]^x)
        return [p[a]^p[b+1] for a,b in queries]
