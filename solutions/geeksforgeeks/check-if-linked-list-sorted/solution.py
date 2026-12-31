class Solution:
    def isSorted(self,head):
        up=down=False
        while head and head.next:
            up |= head.data<head.next.data
            down |= head.data>head.next.data
            if up and down: return False
            head=head.next
        return True
