for _ in range(int(input())):
    x=int(input())
    s=input()
    d=s.count("C")-s.count("N")
    print(x*(60 if d>0 else 40 if d<0 else 55))
