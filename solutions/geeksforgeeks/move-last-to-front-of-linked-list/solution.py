class Solution:
    def moveToFront(self, head):
        if not head or not head.next:
            return head
        cur = head
        while cur.next.next:
            cur = cur.next
        last = cur.next
        cur.next = None
        last.next = head
        return last
