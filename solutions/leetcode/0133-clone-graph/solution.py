class Solution:
 def cloneGraph(self,node:'Node')->'Node':
  if not node:return None
  clones={node:Node(node.val)};q=[node]
  for u in q:
   for v in u.neighbors:
    if v not in clones:clones[v]=Node(v.val);q.append(v)
    clones[u].neighbors.append(clones[v])
  return clones[node]
