class Solution:
 def kthSmallest(self,root:Optional[TreeNode],k:int)->int:
  st=[];n=root
  while True:
   while n:st.append(n);n=n.left
   n=st.pop();k-=1
   if k==0:return n.val
   n=n.right
