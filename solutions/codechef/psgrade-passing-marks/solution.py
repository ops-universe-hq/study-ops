for _ in range(int(input())):
    a,b,c,t,x,y,z=map(int,input().split())
    print("YES" if x>=a and y>=b and z>=c and x+y+z>=t else "NO")
