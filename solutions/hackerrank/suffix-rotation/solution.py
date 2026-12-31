import sys
it=iter(sys.stdin.buffer.read().split())
def solve(s):
    active=list(range(len(s)))
    dp={0:0}
    for ch in sorted(set(s))[:-1]:
        starts=[]
        ends=[]
        for j,u in enumerate(active):
            if s[u]==ch and s[active[j-1]]!=ch: starts.append(u)
            if s[u]!=ch and s[active[j-1]]==ch: ends.append(u)
        if ends[0]<starts[0]: ends.append(ends.pop(0))
        r=len(starts)
        base=min(dp.values())+r
        free=[dp.get(x,10**12)+r-1 for x in starts]
        best=min(free)
        if r==1:
            dp={ends[0]:min(base,best)}
        else:
            k=free.index(best)
            second=min(free[:k]+free[k+1:])
            dp={u:min(base,second if j==k else best) for j,u in enumerate(ends)}
        active=[i for i in active if s[i]!=ch]
    return min(dp.values())
for _ in range(int(next(it))):
    print(solve(next(it)))
