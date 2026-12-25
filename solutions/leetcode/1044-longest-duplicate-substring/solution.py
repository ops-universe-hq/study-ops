class Solution:
    def longestDupSubstring(self, s):
        n = len(s)
        order = list(range(n))
        rank = list(map(ord,s))
        k = 1
        while k<n:
            keys = [(rank[i],rank[i+k] if i+k<n else -1) for i in range(n)]
            order.sort(key=keys.__getitem__)
            rank = [0]*n
            for a,b in zip(order,order[1:]):
                rank[b] = rank[a]+(keys[a]!=keys[b])
            if rank[order[-1]]==n-1:
                break
            k *= 2
        start = best = h = 0
        for i in range(n):
            if rank[i]==0:
                h = 0
                continue
            j = order[rank[i]-1]
            while max(i,j)+h<n and s[i+h]==s[j+h]:
                h += 1
            if h>best:
                start,best = i,h
            h = max(0,h-1)
        return s[start:start+best]
