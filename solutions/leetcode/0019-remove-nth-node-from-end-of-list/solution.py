class Solution:
 def removeNthFromEnd(self,head:Optional[ListNode],n:int)->Optional[ListNode]:
  d=ListNode(0,head);a=b=d
  for _ in range(n):b=b.next
  while b.next:a=a.next;b=b.next
  a.next=a.next.next
  return d.next
