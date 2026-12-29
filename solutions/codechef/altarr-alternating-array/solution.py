for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    k=sum((x+i)%2 for i,x in enumerate(a))
    print(min(k,len(a)-k))
