class Solution:
 def rotateRight(self,head:Optional[ListNode],k:int)->Optional[ListNode]:
  if not head or not head.next:return head
  n=1;t=head
  while t.next:n+=1;t=t.next
  k%=n
  if not k:return head
  t.next=head
  steps=n-k;new=head
  for _ in range(steps-1):new=new.next
  ans=new.next;new.next=None
  return ans
