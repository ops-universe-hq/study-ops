for _ in range(int(input())):
    a,b,c,d,e=map(int,input().split())
    x,y=abs(a-c)*e,abs(b-c)*d
    print("Chef" if x<y else "Kefa" if y<x else "Draw")
