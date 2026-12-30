for _ in range(int(input())):
    h,c,t=map(float,input().split())
    print([5,6,6,9,6,7,8,10][(h>50)+2*(c<0.7)+4*(t>5600)])
