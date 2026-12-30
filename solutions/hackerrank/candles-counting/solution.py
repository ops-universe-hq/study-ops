import sys
def solve():
    read=sys.stdin.buffer.readline
    n,k=map(int,read().split())
    a=[tuple(map(int,read().split())) for _ in range(n)]
    M=1000000007
    H=max(x for x,c in a)
    ans=0
    for m in range(1,1<<k):
        bit=[0]*(H+1)
        count=0
        for h,c in a:
            if not (m>>(c-1)&1): continue
            j=h-1
            v=1
            while j:
                v+=bit[j]
                j&=j-1
            v%=M
            count+=v
            j=h
            while j<=H:
                bit[j]+=v
                j+=j&-j
        ans+=count if (k-m.bit_count())%2==0 else -count
    print(ans%M)
solve()
