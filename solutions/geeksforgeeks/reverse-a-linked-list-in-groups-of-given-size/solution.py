class Solution:
    def reverseKGroup(self, head, k):
        dummy = Node(0)
        dummy.next = head
        group_prev = dummy
        while group_prev.next:
            current = group_prev.next
            previous = None
            for _ in range(k):
                if current is None:
                    break
                following = current.next
                current.next = previous
                previous = current
                current = following
            tail = group_prev.next
            group_prev.next = previous
            tail.next = current
            group_prev = tail
        return dummy.next
