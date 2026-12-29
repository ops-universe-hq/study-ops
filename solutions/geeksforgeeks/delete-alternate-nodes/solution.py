class Solution:
    def deleteAlt(self, head):
        cur = head
        while cur and cur.next:
            cur.next = cur.next.next
            cur = cur.next
        return head
