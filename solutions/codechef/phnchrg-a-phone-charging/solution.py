for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(max(0,80-a)*b+min(20,100-a)*c)
