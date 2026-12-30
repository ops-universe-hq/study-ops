for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    odd=[i for i,x in enumerate(a) if x%2]
    print(len(a) if len(odd)%2==0 else max(odd[-1],len(a)-1-odd[0]))
