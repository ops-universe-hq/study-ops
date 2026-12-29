class Solution:
    def sumofNodes(self, head, n):
        cur = head
        total = 0
        while cur:
            total += cur.data
            if n:
                n -= 1
            else:
                total -= head.data
                head = head.next
            cur = cur.next
        return total
