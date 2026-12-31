class Solution:
    def givenSumPairs(self, head, target):
        tail = head
        while tail and tail.next:
            tail = tail.next
        out = []
        while head and tail and head.data<tail.data:
            v = head.data+tail.data
            if v==target:
                out.append([head.data,tail.data])
            if v<=target:
                head = head.next
            if v>=target:
                tail = tail.prev
        return out
