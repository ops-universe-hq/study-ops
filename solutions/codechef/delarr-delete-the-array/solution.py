import sys
input=sys.stdin.buffer.readline
P=998244353
inv=[0,1]
for _ in range(int(input())):
    n,m=map(int,input().split())
    while len(inv)<=n//2:
        i=len(inv)
        inv.append(P-P//i*inv[P%i]%P)
    power=pow(m,n,P)
    step=pow(m*m,P-2,P)
    bad=ans=0
    central=1
    allways=1
    for i in range(1,n//2+1):
        bad=(bad*m*m+central*(1-(m-1)*(i-1)*inv[i]%P))%P
        central=central*(4*i-2)%P*(m-1)%P*inv[i]%P
        allways=allways*m*m%P
        power=power*step%P
        ans=(ans+(n-2*i+1)*power%P*((allways-m*bad)%P))%P
    print(ans)
