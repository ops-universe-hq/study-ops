for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print(0 if b+c+d<=a else 1 if min(b,c)+d<=a else 2)
