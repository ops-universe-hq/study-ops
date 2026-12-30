import sys
read=sys.stdin.buffer.readline
n,dx,dy=map(int,read().split())
cities=[tuple(map(int,read().split())) for _ in range(n)]
leaves={}
def build(a,parent):
    if len(a)==1:
        x,y,h,p=a[0]
        node=[0,x,x,y,y,None,None,parent]
        leaves[h]=node
        return node
    x0=min(a)[0]
    x1=max(a)[0]
    y0=min(v[1] for v in a)
    y1=max(v[1] for v in a)
    axis=int((x1-x0)*(dy+1)<(y1-y0)*(dx+1))
    a.sort(key=lambda v:v[axis])
    mid=len(a)//2
    node=[0,x0,x1,y0,y1,None,None,parent]
    node[5]=build(a[:mid],node)
    node[6]=build(a[mid:],node)
    return node
root=build(cities,None)
def solve():
    ans=-10**20
    for x,y,h,p in sorted(cities,key=lambda c:c[2]):
        l,r,u,v=x-dx,x+dx,y-dy,y+dy
        best=0
        stack=[root]
        while stack:
            z=stack.pop()
            if z[0]<=best: continue
            val,a,b,c,d,left,right,_=z
            if b<l or a>r or d<u or c>v: continue
            if a>=l and b<=r and c>=u and d<=v:
                best=val
            else:
                if left[0]>right[0]: left,right=right,left
                stack.append(left)
                stack.append(right)
        p+=best
        ans=max(ans,p)
        z=leaves[h]
        while z and p>z[0]:
            z[0]=p
            z=z[7]
    print(ans)
solve()
