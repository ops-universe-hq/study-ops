class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        d=ListNode(0,head); group_prev=d
        while True:
            kth=group_prev
            for _ in range(k):
                kth=kth.next
                if not kth:return d.next
            nxt=kth.next; prev=nxt; cur=group_prev.next
            while cur is not nxt:
                tmp=cur.next;cur.next=prev;prev=cur;cur=tmp
            tmp=group_prev.next;group_prev.next=kth;group_prev=tmp
