for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(max(0,2*max(a,b,c)-a-b-c+1))
