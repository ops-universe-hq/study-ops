class Solution:
    def getLength(self,head):
        n=0
        cur=head
        while cur:
            n+=1
            cur=cur.next
            if cur is head: break
        return n
