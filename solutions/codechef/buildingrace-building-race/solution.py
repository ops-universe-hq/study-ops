for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print("Chef" if a*d<b*c else "Chefina" if a*d>b*c else "Both")
