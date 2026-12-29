class Solution:
    def mergeKLists(self, arr):
        from heapq import heapify,heappop,heappush
        heap = [(n.data,i,n) for i,n in enumerate(arr) if n]
        heapify(heap)
        tail = dummy = Node(0)
        while heap:
            v,i,node = heappop(heap)
            if node.next:
                heappush(heap,(node.next.data,i,node.next))
            tail.next = node
            tail = node
        return dummy.next
