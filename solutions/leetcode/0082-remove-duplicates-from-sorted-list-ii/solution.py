class Solution:
    def deleteDuplicates(self,head):
        prev=dummy=ListNode(0,head)
        while head:
            if head.next and head.val==head.next.val:
                x=head.val
                while head and head.val==x: head=head.next
                prev.next=head
            else:
                prev=head
                head=head.next
        return dummy.next
