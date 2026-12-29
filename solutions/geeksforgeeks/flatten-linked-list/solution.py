class Solution:
    def flatten(self, head):
        from heapq import heapify,heappop,heappush
        heap = []
        while head:
            heap.append((head.data,len(heap),head))
            head = head.next
        heapify(heap)
        dummy = tail = Node(0)
        while heap:
            value,i,node = heappop(heap)
            if node.bottom:
                heappush(heap,(node.bottom.data,i,node.bottom))
            node.next = None
            tail.bottom = node
            tail = node
        tail.bottom = None
        return dummy.bottom
