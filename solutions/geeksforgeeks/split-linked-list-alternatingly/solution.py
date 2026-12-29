class Solution:
    def alternatingSplitList(self, head):
        a = head
        b = head.next if head else None
        while a:
            nxt = a.next
            a.next = nxt.next if nxt else None
            a = nxt
        return [head,b]
