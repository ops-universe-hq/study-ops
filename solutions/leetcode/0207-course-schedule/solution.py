class Solution:
 def canFinish(self,numCourses:int,prerequisites:List[List[int]])->bool:
  g=[[] for _ in range(numCourses)];ind=[0]*numCourses
  for a,b in prerequisites:g[b].append(a);ind[a]+=1
  q=[i for i in range(numCourses) if ind[i]==0];seen=0
  for u in q:
   seen+=1
   for v in g[u]:ind[v]-=1
   for v in g[u]:
    if ind[v]==0:q.append(v)
  return seen==numCourses
