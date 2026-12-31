import sys
read=sys.stdin.buffer.readline
out=[]
for _ in range(int(read())):
    p=[0]*100001
    for _ in range(int(read())):
        x,y=map(int,read().split())
        p[x]=y
    up=[p]
    for i in range(16):
        a=up[-1]
        up.append([a[x] for x in a])
    for _ in range(int(read())):
        q=list(map(int,read().split()))
        x=q[1]
        if q[0]==0:
            y=q[2]
            for a in up:
                a[y]=x
                x=a[x]
        elif q[0]==1:
            for a in up: a[x]=0
        else:
            k=q[2]
            if k>100000: x=0
            while k and x:
                x=up[k.bit_length()-1][x]
                k-=1<<(k.bit_length()-1)
            out.append(str(x))
print('\n'.join(out))
