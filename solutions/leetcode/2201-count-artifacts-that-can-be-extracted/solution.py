class Solution:
    def digArtifacts(self, n, artifacts, dig):
        dug = set(map(tuple,dig))
        return sum(all((r,c) in dug for r in range(a,x+1) for c in range(b,y+1)) for a,b,x,y in artifacts)
