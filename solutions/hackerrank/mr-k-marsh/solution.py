m,n=map(int,input().split())
rows=[int(input().replace('.','1').replace('x','0'),2) for _ in range(m)]
best=0
for i,a in enumerate(rows):
    if m-1-i+n-1<=best: break
    v=a
    for j in range(i+1,m):
        v &= rows[j]
        if v.bit_count()<2: break
        h=j-i
        if h+n-1<=best: continue
        blocked=~(a&rows[j])
        x=v
        while x:
            left=x & -x
            bad=blocked & -left
            limit=bad & -bad
            segment=x & (limit-1)
            width=segment.bit_length()-left.bit_length()
            if width: best=max(best,h+width)
            x ^= segment
print(2*best if best else 'impossible')
