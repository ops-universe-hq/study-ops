class Solution:
 def isSymmetric(self,root:Optional[TreeNode])->bool:
  def f(a,b):
   if not a or not b:return a is b
   return a.val==b.val and f(a.left,b.right) and f(a.right,b.left)
  return f(root,root)
