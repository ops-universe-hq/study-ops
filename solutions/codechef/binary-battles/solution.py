for _ in range(int(input())):
    a,b,c=map(int,input().split())
    r=a.bit_length()-1
    print(r*b+max(0,r-1)*c)
