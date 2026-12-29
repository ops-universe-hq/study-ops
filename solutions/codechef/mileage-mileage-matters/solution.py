for _ in range(int(input())):
    n,x,y,a,b=map(int,input().split())
    print("PETROL" if x*b<y*a else "DIESEL" if x*b>y*a else "ANY")
