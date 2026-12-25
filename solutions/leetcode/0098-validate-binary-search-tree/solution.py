class Solution:
 def isValidBST(self,root:Optional[TreeNode])->bool:
  def f(n,lo,hi):
   if not n:return True
   return lo<n.val<hi and f(n.left,lo,n.val) and f(n.right,n.val,hi)
  return f(root,float('-inf'),float('inf'))
