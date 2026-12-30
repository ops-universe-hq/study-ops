for _ in range(int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    z=a.pop() if n%2==0 else 0
    ones=a.pop()
    if not a: a=[1]
    elif a[-1]==1:
        a.pop()
        a[-1]+=1
    else:
        a[-1]-=1
        a.append(1)
    a.append(z+1)
    if ones>1: a.append(ones-1)
    print(len(a))
    print(*a)
