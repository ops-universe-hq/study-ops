class Solution:
    def mergeKLists(self, lists):
        import heapq
        h = [(x.val,i,x) for i,x in enumerate(lists) if x]
        heapq.heapify(h)
        root = tail = ListNode()
        while h:
            _, i, node = heapq.heappop(h)
            tail.next = node
            tail = node
            if node.next:
                heapq.heappush(h,(node.next.val,i,node.next))
        return root.next
