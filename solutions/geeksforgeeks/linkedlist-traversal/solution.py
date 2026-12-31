class Solution:
    def printList(self,head):
        while head:
            print(head.data,end=' ')
            head=head.next
