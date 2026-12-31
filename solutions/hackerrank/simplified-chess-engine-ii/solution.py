from functools import lru_cache
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
R=[(1,0),(0,1),(-1,0),(0,-1)]
N=[(x,y) for x in range(-2,3) for y in range(-2,3) if abs(x*y)==2]
rays={}
for i in range(16):
    for p,dirs in zip('QRBNPp',[R+D,R,D,N,[(0,1),(1,1),(-1,1)],[(0,-1),(1,-1),(-1,-1)]]):
        paths=[]
        for dx,dy in dirs:
            x,y=i%4,i//4
            path=[]
            for j in range(1 if p in 'NPp' else 3):
                x+=dx
                y+=dy
                if not (0<=x<4 and 0<=y<4): break
                path.append(y*4+x)
            if path: paths.append(path)
        rays[i,p]=paths
def attacks(board,white):
    i=board.index('q' if white else 'Q')
    for p in 'RBN':
        for ray in rays[i,p]:
            for j in ray:
                t=board[j]
                if t=='.': continue
                if t.isupper()==white and (t.upper()==p or (p!='N' and t.upper()=='Q')): return True
                break
    for ray in rays[i,'p' if white else 'P']:
        j=ray[0]
        if i%4!=j%4 and board[j]==('P' if white else 'p'): return True
    return False
@lru_cache(120000)
def win(board,m):
    white=m%2==1
    if attacks(board,white): return white
    if m==1: return False
    choices=[]
    for i,t in enumerate(board):
        if t=='.' or t.isupper()!=white: continue
        p=t if t=='p' else t.upper()
        for ray in rays[i,p]:
            for j in ray:
                a=board[j]
                if a!='.' and a.isupper()==white: break
                if p in 'Pp' and (a=='.')!=(i%4==j%4): break
                if p in 'Pp' and j//4 in (0,3):
                    for z in ('RNB' if white else 'rnb'): choices.append((2,i,j,z))
                else: choices.append((int(a!='.'),i,j,t))
                if a!='.': break
    for _,i,j,z in sorted(choices,reverse=True):
        b=list(board)
        b[i]='.'
        b[j]=z
        if win(''.join(b),m-1)==white: return white
    return not white
for _ in range(int(input())):
    w,b,m=map(int,input().split())
    board=['.']*16
    for i in range(w+b):
        t,c,r=input().split()
        board[(int(r)-1)*4+ord(c)-65]=t if i<w else t.lower()
    print('YES' if win(''.join(board),m-(m%2==0)) else 'NO')
