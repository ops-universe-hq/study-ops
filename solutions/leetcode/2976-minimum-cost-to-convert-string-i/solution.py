class Solution:
    def minimumCost(self, source, target, original, changed, cost):
        from string import ascii_lowercase as letters
        d = {a:{b:0 if a==b else float('inf') for b in letters} for a in letters}
        for a,b,w in zip(original,changed,cost):
            d[a][b] = min(d[a][b],w)
        for k in letters:
            for a in letters:
                for b in letters:
                    d[a][b] = min(d[a][b],d[a][k]+d[k][b])
        total = sum(d[a][b] for a,b in zip(source,target))
        return -1 if total==float('inf') else total
