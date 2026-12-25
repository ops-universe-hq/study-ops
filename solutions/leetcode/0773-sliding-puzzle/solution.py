from collections import deque
class Solution:
    def slidingPuzzle(self, board: List[List[int]]) -> int:
        start=''.join(map(str,board[0]+board[1]));target='123450';adj=((1,3),(0,2,4),(1,5),(0,4),(1,3,5),(2,4))
        q=deque([(start,start.index('0'),0)]);seen={start}
        while q:
            s,z,d=q.popleft()
            if s==target:return d
            for j in adj[z]:
                a=list(s);a[z],a[j]=a[j],a[z];t=''.join(a)
                if t not in seen:seen.add(t);q.append((t,j,d+1))
        return -1
