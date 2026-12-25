class Solution:
 def addTwoNumbers(self,l1:Optional[ListNode],l2:Optional[ListNode])->Optional[ListNode]:
  d=ListNode();t=d;carry=0
  while l1 or l2 or carry:
   a=l1.val if l1 else 0;b=l2.val if l2 else 0;carry,s=divmod(a+b+carry,10);t.next=ListNode(s);t=t.next
   if l1:l1=l1.next
   if l2:l2=l2.next
  return d.next
