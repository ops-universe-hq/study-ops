class Solution:
    def minDifference(self,nums,queries):
        from bisect import bisect_left
        pos=[[] for _ in range(101)]
        for i,x in enumerate(nums): pos[x].append(i)
        ans=[]
        for l,r in queries:
            last=-101
            best=101
            for x,a in enumerate(pos):
                if not a: continue
                i=bisect_left(a,l)
                if i<len(a) and a[i]<=r:
                    best=min(best,x-last)
                    last=x
                    if best==1: break
            ans.append(best if best<101 else -1)
        return ans
