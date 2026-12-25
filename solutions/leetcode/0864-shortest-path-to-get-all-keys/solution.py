from collections import deque
class Solution:
    def shortestPathAllKeys(self, grid: List[str]) -> int:
        m,n=len(grid),len(grid[0]);keys=0
        for r in range(m):
            for c,ch in enumerate(grid[r]):
                if ch=='@':start=(r,c)
                if ch.islower():keys+=1
        target=(1<<keys)-1;q=deque([(start[0],start[1],0,0)]);seen={(start[0],start[1],0)}
        while q:
            r,c,mask,d=q.popleft()
            if mask==target:return d
            for a,b in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
                if not(0<=a<m and 0<=b<n) or grid[a][b]=='#':continue
                ch=grid[a][b];nm=mask
                if ch.isupper() and not(mask>>(ord(ch.lower())-97)&1):continue
                if ch.islower():nm|=1<<(ord(ch)-97)
                state=(a,b,nm)
                if state not in seen:seen.add(state);q.append((a,b,nm,d+1))
        return -1
