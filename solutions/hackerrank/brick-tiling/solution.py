from functools import lru_cache
P=1000000007
for _ in range(int(input())):
    n,m=map(int,input().split())
    s=''.join(input().strip() for i in range(n))
    if s.count('.')%4:
        print(0)
        continue
    shapes=set()
    for i in (-1,1):
        for j in (-1,1):
            for swap in range(2):
                a=[(0,0),(0,i),(0,2*i),(j,0)]
                if swap: a=[(y,x) for x,y in a]
                r,c=min(a)
                shapes.add(tuple(sorted((x-r,y-c) for x,y in a)))
    opts=[]
    for i in range(n*m):
        r,c=divmod(i,m)
        opts.append([sum(1<<(x*m+y) for x,y in a) for a in shapes if all(r+x<n and 0<=c+y<m and s[i+x*m+y]=='.' for x,y in a)])
    @lru_cache(None)
    def solve(i,mask):
        while i<n*m and (s[i]=='#' or mask&1):
            i+=1
            mask>>=1
        if i==n*m: return 1
        z=0
        for a in opts[i]:
            if not a&mask: z+=solve(i+1,(mask|a)>>1)
        return z%P
    print(solve(0,0))
    solve.cache_clear()
