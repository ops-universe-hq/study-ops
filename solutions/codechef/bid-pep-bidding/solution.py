for _ in range(int(input())):
    input()
    a,b,c,d=[sum(map(int,input().split())) for i in range(4)]
    print("A" if a>c and b>d else "P" if a<c and b<d else "DRAW")
