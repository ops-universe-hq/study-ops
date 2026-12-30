import sys
read=sys.stdin.readline
s=[]
undo=[]
for _ in range(int(read())):
    q=read().split()
    if q[0]=='1':
        undo.append(len(q[1]))
        s.extend(q[1])
    elif q[0]=='2':
        k=int(q[1])
        undo.append(s[-k:])
        del s[-k:]
    elif q[0]=='3': print(s[int(q[1])-1])
    else:
        v=undo.pop()
        if isinstance(v,int): del s[-v:]
        else: s.extend(v)
