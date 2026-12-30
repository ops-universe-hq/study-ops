for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print(-1 if (a+b+c+d)%2 else 1 if abs(a-c)==abs(b-d) else 2)
