class Solution:
 def findOrder(self,numCourses:int,prerequisites:List[List[int]])->List[int]:
  g=[[] for _ in range(numCourses)];ind=[0]*numCourses
  for a,b in prerequisites:g[b].append(a);ind[a]+=1
  q=[i for i in range(numCourses) if ind[i]==0];out=[]
  for u in q:
   out.append(u)
   for v in g[u]:
    ind[v]-=1
    if ind[v]==0:q.append(v)
  return out if len(out)==numCourses else []
