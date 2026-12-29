class Solution:
    def getNode(self, head, k):
        while head and k>1:
            head = head.next
            k -= 1
        return head.data if head and k==1 else -1
