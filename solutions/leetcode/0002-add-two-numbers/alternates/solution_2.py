class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        d=cur=ListNode(); carry=0
        while l1 or l2 or carry:
            a=l1.val if l1 else 0;b=l2.val if l2 else 0
            carry,v=divmod(a+b+carry,10);cur.next=ListNode(v);cur=cur.next
            if l1:l1=l1.next
            if l2:l2=l2.next
        return d.next
