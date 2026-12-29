input()
a=set(map(int,input().split()))
ops={f.__name__:f for f in (a.update,a.intersection_update,a.symmetric_difference_update,a.difference_update)}
for _ in range(int(input())):
    name,n=input().split()
    ops[name](set(map(int,input().split())))
print(sum(a))
