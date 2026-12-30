for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    x,y=a+10*c,b+10*d
    print("Chef" if x<y else "Chefina" if x>y else "Draw")
