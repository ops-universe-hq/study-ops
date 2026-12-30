class Solution:
    def pathExistenceQueries(self,n,nums,maxDiff,queries):
        order = sorted(range(n),key=nums.__getitem__)
        a = [nums[i] for i in order]
        pos = [0]*n
        for i,u in enumerate(order): pos[u]=i
        jumps = [[bisect_right(a,x+maxDiff)-1 for x in a]]
        for _ in range(n.bit_length()):
            prev = jumps[-1]
            jumps.append([prev[x] for x in prev])
        ans = []
        for u,v in queries:
            l,r = sorted((pos[u],pos[v]))
            if l==r:
                ans.append(0)
                continue
            d = 0
            for j in reversed(range(len(jumps))):
                if jumps[j][l]<r:
                    l = jumps[j][l]
                    d += 1<<j
            ans.append(d+1 if jumps[0][l]>=r else -1)
        return ans
