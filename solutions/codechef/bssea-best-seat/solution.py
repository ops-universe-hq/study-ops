input()
a=list(map(int,input().split()))
s=min(a)+max(a)
print(min(a,key=lambda x:(abs(2*x-s),x)))
