class Solution:
    def compare(self, head1, head2):
        while head1 and head2:
            if head1.data!=head2.data:
                return 1 if head1.data>head2.data else -1
            head1,head2 = head1.next,head2.next
        return int(head1 is not None)-int(head2 is not None)
