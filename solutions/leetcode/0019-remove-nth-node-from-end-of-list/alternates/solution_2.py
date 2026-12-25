class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        d=ListNode(0,head);fast=slow=d
        for _ in range(n):fast=fast.next
        while fast.next:fast=fast.next;slow=slow.next
        slow.next=slow.next.next
        return d.next
