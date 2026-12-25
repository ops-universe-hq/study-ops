class Solution:
 def isBalanced(self,root:Optional[TreeNode])->bool:
  def h(n):
   if not n:return 0
   a=h(n.left)
   if a<0:return -1
   b=h(n.right)
   if b<0 or abs(a-b)>1:return -1
   return max(a,b)+1
  return h(root)>=0
