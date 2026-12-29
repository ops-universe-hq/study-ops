for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    x,y=a*a+b*b,c*c+d*d
    print("ALEX" if x>y else "BOB" if y>x else "EQUAL")
