class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Solution:
    def intersectPoint(self, head1, head2):
        if not head1 or not head2:
            return None

        curr1 = head1
        curr2 = head2

        while curr1 != curr2:
            curr1 = curr1.next if curr1 else head2
            curr2 = curr2.next if curr2 else head1

        return curr1
