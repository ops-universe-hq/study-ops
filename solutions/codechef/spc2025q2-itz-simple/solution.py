for _ in range(int(input())):
    a,b,c=map(int,input().split())
    v=list(map(int,input().split()))
    x,y=b+max(v),c+sum(v)-max(v)
    print("Ved" if x>y else "Varun" if y>x else "Equal")
