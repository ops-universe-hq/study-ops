class Solution:
    def mergeList(self, head1, head2):
        a,b = head1,head2
        while a and b:
            x,y = a.next,b.next
            a.next = b
            b.next = x
            a,b = x,y
        return [head1,b]
