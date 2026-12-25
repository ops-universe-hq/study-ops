import heapq
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        h=[]
        for i,node in enumerate(lists):
            if node:heapq.heappush(h,(node.val,i,node))
        d=cur=ListNode()
        while h:
            _,i,node=heapq.heappop(h);cur.next=node;cur=cur.next
            if node.next:heapq.heappush(h,(node.next.val,i,node.next))
        return d.next
