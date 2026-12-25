class Solution:
    def canDistribute(self, nums, quantity):
        from collections import Counter
        from functools import cache
        quantity.sort(reverse=True)
        @cache
        def dfs(i,counts):
            if i==len(quantity):
                return True
            for j,x in enumerate(counts):
                if x<quantity[i]:
                    break
                if j and x==counts[j-1]:
                    continue
                nxt = list(counts)
                nxt[j] -= quantity[i]
                if dfs(i+1,tuple(sorted(nxt,reverse=True))):
                    return True
            return False
        a = sorted(Counter(nums).values(),reverse=True)
        return dfs(0,tuple(a[:len(quantity)]))
