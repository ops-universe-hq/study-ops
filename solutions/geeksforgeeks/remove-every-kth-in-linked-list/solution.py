class Solution:
    def deleteK(self, head, k):
        if k == 1:
            return None
        cur, i = head, 1
        while cur and cur.next:
            if (i+1) % k == 0:
                cur.next = cur.next.next
                i += 1
            cur = cur.next
            i += 1
        return head
