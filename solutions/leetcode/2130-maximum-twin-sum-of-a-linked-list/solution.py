class Solution:
    def pairSum(self, head):
        values = []
        while head:
            values.append(head.val)
            head = head.next
        return max(a+b for a,b in zip(values,reversed(values)))
