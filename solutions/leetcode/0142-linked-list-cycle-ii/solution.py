class Solution:
    def detectCycle(self,head):
        slow=fast=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
            if slow is fast:
                while head is not slow:
                    head,slow=head.next,slow.next
                return head
        return None
