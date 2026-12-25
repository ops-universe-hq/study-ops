class Solution:
    def reorderList(self, head):
        if not head: return
        a=b=head
        while b.next and b.next.next:
            a=a.next
            b=b.next.next
        p,a.next=a.next,None
        r=None
        while p:
            p.next,r,p=r,p,p.next
        while r:
            n=head.next
            head.next=r
            r.next,r=n,r.next
            head=n
