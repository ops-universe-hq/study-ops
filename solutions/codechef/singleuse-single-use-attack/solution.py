for _ in range(int(input())):
    a,b,c=map(int,input().split())
    print(1+(max(0,a-max(b,c))+b-1)//b)
