import numpy as np
a,b=[np.array(input().split(),int) for _ in range(2)]
print(np.inner(a,b))
print(np.outer(a,b))
