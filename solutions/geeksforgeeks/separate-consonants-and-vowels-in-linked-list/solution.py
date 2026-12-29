class Solution:
    def arrange(self, head):
        first = [None, None]
        last = [None, None]
        while head:
            i = int(head.data not in 'aeiou')
            if last[i]:
                last[i].next = head
            else:
                first[i] = head
            last[i] = head
            head = head.next
        if last[1]:
            last[1].next = None
        if last[0]:
            last[0].next = first[1]
        return first[0] or first[1]
