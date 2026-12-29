for _ in range(int(input())):
    a,b,c=map(int,input().split())
    on=False
    ans=0
    for t in map(int,input().split()):
        if t<b and not on:
            on=True
            ans+=1
        elif t>c:
            on=False
    print(ans)
