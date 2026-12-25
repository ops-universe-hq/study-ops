class Solution:
    def reverseBetween(self,head,left,right):
        p=dummy=ListNode(0,head)
        for _ in range(left-1): p=p.next
        tail=p.next
        for _ in range(right-left):
            node=tail.next
            tail.next=node.next
            node.next=p.next
            p.next=node
        return dummy.next
