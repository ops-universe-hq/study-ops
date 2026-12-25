class Solution:
    def splitListToParts(self,head,k):
        n=0
        p=head
        while p:
            n+=1
            p=p.next
        size,r=divmod(n,k)
        ans=[]
        for i in range(k):
            ans.append(head)
            for _ in range(size+(i<r)):
                node=head
                head=head.next
            if ans[-1]: node.next=None
        return ans
