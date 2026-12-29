class Solution:
    def sortKSortedDLL(self, head, k):
        from heapq import heappush,heappop
        heap = []
        first = tail = None
        i = 0
        while head or heap:
            while head and len(heap)<=k:
                heappush(heap,(head.data,i,head))
                i += 1
                head = head.next
            node = heappop(heap)[2]
            node.prev = tail
            node.next = None
            if tail:
                tail.next = node
            else:
                first = node
            tail = node
        return first
