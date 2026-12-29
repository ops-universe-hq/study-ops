class Solution:
    def partition(self, head, x):
        starts = [Node(0) for _ in range(3)]
        tails = starts.copy()
        while head:
            i = 0 if head.data<x else 1 if head.data==x else 2
            tails[i].next = head
            tails[i] = head
            head = head.next
        tails[2].next = None
        tails[1].next = starts[2].next
        tails[0].next = starts[1].next
        return starts[0].next
