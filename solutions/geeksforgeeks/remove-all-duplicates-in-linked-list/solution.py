class Solution:
    def removeDuplicates(self,head):
        dummy=tail=Node(0)
        while head:
            nxt=head.next
            while nxt and nxt.data==head.data: nxt=nxt.next
            if nxt is head.next:
                tail.next=head
                tail=head
            head=nxt
        tail.next=None
        return dummy.next
