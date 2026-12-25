class Solution:
 def zigzagLevelOrder(self,root:Optional[TreeNode])->List[List[int]]:
  if not root:return []
  q=[root];out=[];rev=False
  while q:
   row=[];nxt=[]
   for x in q:
    row.append(x.val)
    if x.left:nxt.append(x.left)
    if x.right:nxt.append(x.right)
   out.append(row[::-1] if rev else row);rev=not rev;q=nxt
  return out
