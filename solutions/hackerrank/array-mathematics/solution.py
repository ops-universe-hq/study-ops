import numpy as np
n,m=map(int,input().split())
a=np.array([input().split() for _ in range(n)],int)
b=np.array([input().split() for _ in range(n)],int)
for v in (a+b,a-b,a*b,a//b,a%b,a**b): print(v)
