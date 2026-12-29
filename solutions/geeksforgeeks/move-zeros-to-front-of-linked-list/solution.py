class Solution:
    def moveZeroes(self, head):
        cur = head
        while cur and cur.next:
            if cur.next.data == 0:
                node = cur.next
                cur.next = node.next
                node.next = head
                head = node
            else:
                cur = cur.next
        return head
