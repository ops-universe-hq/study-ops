class Node:
    def __init__(self, x):
        self.data = x
        self.next = None

class Solution:
    def deleteMid(self, head):
        if not head or not head.next:
            return None

        slow = head
        fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        if prev:
            prev.next = slow.next

        return head
