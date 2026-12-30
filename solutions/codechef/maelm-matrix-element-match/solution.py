from collections import Counter
n,m=int(input()),int(input())
def mat(k):
    return Counter(x for _ in range(k) for x in map(int,input().split()))
a,b=mat(n),mat(m)
print("FALSE" if b-a else "TRUE")
