class Solution:
 def pacificAtlantic(self,heights:List[List[int]])->List[List[int]]:
  if not heights:return []
  m=len(heights);n=len(heights[0])
  def reach(starts):
   seen=set(starts);q=list(starts)
   for r,c in q:
    for x,y in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
     if 0<=x<m and 0<=y<n and (x,y) not in seen and heights[x][y]>=heights[r][c]:seen.add((x,y));q.append((x,y))
   return seen
  p=reach([(i,0) for i in range(m)]+[(0,j) for j in range(n)])
  a=reach([(i,n-1) for i in range(m)]+[(m-1,j) for j in range(n)])
  return [[i,j] for i,j in p&a]
