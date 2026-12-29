import numpy as np
np.set_printoptions(legacy='1.13')
a=np.array(input().split(),float)
for f in (np.floor,np.ceil,np.rint): print(f(a))
