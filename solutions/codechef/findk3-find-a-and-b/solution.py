for _ in range(int(input())):
    a,b,c=map(int,input().split())
    for x,y in [(a*b,c),(a*c,b),(b*c,a)]:
        if x%y==0:
            print(x,y)
            break
    else:
        print(-1)
