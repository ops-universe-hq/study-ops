class Solution:
    def addPolynomial(self, head1, head2):
        tail = dummy = Node(0,0)
        while head1 or head2:
            if not head2 or (head1 and head1.pow>head2.pow):
                c,p = head1.coeff,head1.pow
                head1 = head1.next
            elif not head1 or head2.pow>head1.pow:
                c,p = head2.coeff,head2.pow
                head2 = head2.next
            else:
                c,p = head1.coeff+head2.coeff,head1.pow
                head1,head2 = head1.next,head2.next
            if c:
                tail.next = Node(c,p)
                tail = tail.next
        return dummy.next
