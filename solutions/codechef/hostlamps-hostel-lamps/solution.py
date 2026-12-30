from math import isqrt
for _ in range(int(input())):
    print(sum(isqrt(i)%2 for i in range(1,int(input())+1)))
