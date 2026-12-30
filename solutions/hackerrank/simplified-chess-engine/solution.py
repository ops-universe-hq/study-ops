from functools import lru_cache
r=[(1,0),(-1,0),(0,1),(0,-1)]
b=[(x,y) for x in (-1,1) for y in (-1,1)]
n=[(x,y) for x in range(-2,3) for y in range(-2,3) if x*x+y*y==5]
rays={}
for p,dirs in zip('QRBN',[r+b,r,b,n]):
    for i in range(16):
        rays[p,i]=[]
        for dx,dy in dirs:
            x,y=divmod(i,4)
            ray=[]
            while True:
                x+=dx
                y+=dy
                if not (0<=x<4 and 0<=y<4): break
                ray.append(x*4+y)
                if p=='N': break
            if ray: rays[p,i].append(ray)
@lru_cache(200000)
def win(s,k):
    moves=[]
    for i,p in enumerate(s):
        if not p.isupper(): continue
        for ray in rays[p,i]:
            for j in ray:
                v=s[j]
                if v=='q': return True
                if v.isupper(): break
                if k>1: moves.append((v!='.',i,j))
                if v!='.': break
    for _,i,j in sorted(moves,reverse=True):
        t=list(s)
        t[i],t[j]='.',s[i]
        if not win(''.join(t).swapcase(),k-1): return True
    return False
for _ in range(int(input())):
    w,b,m=map(int,input().split())
    s=['.']*16
    for i in range(w+b):
        p,x,y=input().split()
        s[4*(ord(x)-65)+int(y)-1]=p if i<w else p.lower()
    print('YES' if win(''.join(s),m if m%2 else m-1) else 'NO')
