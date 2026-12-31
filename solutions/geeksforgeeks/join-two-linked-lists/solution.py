class Solution:
    def joinLists(self,head1,head2):
        if not head1: return head2
        n=head1
        while n.next: n=n.next
        n.next=head2
        return head1
