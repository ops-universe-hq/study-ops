from collections import deque

def knightlOnAChessboard(n):
    result = [[0] * (n - 1) for _ in range(n - 1)]
    for a in range(1, n):
        for b in range(a, n):
            moves = {(sx * a, sy * b) for sx in (-1, 1) for sy in (-1, 1)}
            moves |= {(sx * b, sy * a) for sx in (-1, 1) for sy in (-1, 1)}
            distance = [[-1] * n for _ in range(n)]
            distance[0][0] = 0
            queue = deque([(0, 0)])
            while queue:
                row, col = queue.popleft()
                for dr, dc in moves:
                    nr, nc = row + dr, col + dc
                    if 0 <= nr < n and 0 <= nc < n and distance[nr][nc] == -1:
                        distance[nr][nc] = distance[row][col] + 1
                        queue.append((nr, nc))
            result[a - 1][b - 1] = distance[n - 1][n - 1]
            result[b - 1][a - 1] = distance[n - 1][n - 1]
    return result

def reference(n):
    out = []
    for a in range(1, n):
      row=[]
      for b in range(1,n):
        moves={(sx*a,sy*b) for sx in (-1,1) for sy in (-1,1)}
        moves |= {(sx*b,sy*a) for sx in (-1,1) for sy in (-1,1)}
        dist={(0,0):0}; q=deque([(0,0)])
        while q:
          x,y=q.popleft()
          for dx,dy in moves:
            z=(x+dx,y+dy)
            if 0<=z[0]<n and 0<=z[1]<n and z not in dist:
              dist[z]=dist[(x,y)]+1; q.append(z)
        row.append(dist.get((n-1,n-1),-1))
      out.append(row)
    return out

expected=[[4,4,2,8],[4,2,4,4],[2,4,-1,-1],[8,4,-1,1]]
assert knightlOnAChessboard(5)==expected
count=0
for n in range(2,11):
  assert knightlOnAChessboard(n)==reference(n),n
  count+=(n-1)**2
print(f'official sample + {count} ordered size/pair cases for n=2..10 matched reference BFS')
