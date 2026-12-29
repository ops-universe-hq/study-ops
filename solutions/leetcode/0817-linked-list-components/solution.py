class Solution:
    def numComponents(self,head,nums):
        allowed=set(nums)
        prev=False
        total=0
        while head:
            ok=head.val in allowed
            if ok and not prev: total+=1
            prev=ok
            head=head.next
        return total
