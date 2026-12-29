class Solution:
    def count(self, head, key):
        n = 0
        while head:
            n += head.data==key
            head = head.next
        return n
