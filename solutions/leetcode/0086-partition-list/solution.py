class Solution:
    def partition(self,head,x):
        a=left=ListNode()
        b=right=ListNode()
        while head:
            if head.val<x:
                a.next=head
                a=head
            else:
                b.next=head
                b=head
            head=head.next
        b.next=None
        a.next=right.next
        return left.next
