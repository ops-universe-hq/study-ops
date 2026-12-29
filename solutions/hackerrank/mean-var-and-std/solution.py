import numpy as np
n,m=map(int,input().split())
a=np.array([input().split() for _ in range(n)],int)
print(a.mean(axis=1))
print(a.var(axis=0))
print(round(float(a.std()),11))
