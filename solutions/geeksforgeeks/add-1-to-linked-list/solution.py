class Solution:
    def addOne(self, head):
        dummy = Node(0)
        dummy.next = head
        last = dummy
        cur = head
        while cur:
            if cur.data!=9:
                last = cur
            cur = cur.next
        last.data += 1
        cur = last.next
        while cur:
            cur.data = 0
            cur = cur.next
        return dummy if dummy.data else head
