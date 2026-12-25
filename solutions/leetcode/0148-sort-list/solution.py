class Solution:
    def sortList(self,head):
        if not head or not head.next: return head
        p,f=head,head.next
        while f and f.next: p,f=p.next,f.next.next
        b,p.next=p.next,None
        a,b=self.sortList(head),self.sortList(b)
        tail=dummy=ListNode()
        while a and b:
            if a.val>b.val: a,b=b,a
            tail.next=a
            tail,a=a,a.next
        tail.next=a or b
        return dummy.next
