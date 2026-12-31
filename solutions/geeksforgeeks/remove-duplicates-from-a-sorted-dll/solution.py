class Solution:
    def removeDuplicates(self,headRef):
        n=headRef
        while n:
            while n.next and n.next.data==n.data:
                n.next=n.next.next
            if n.next: n.next.prev=n
            n=n.next
        return headRef
