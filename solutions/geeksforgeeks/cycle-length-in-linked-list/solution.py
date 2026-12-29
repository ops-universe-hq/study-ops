class Solution:
    def lengthOfLoop(self, head):
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                length = 1
                fast = fast.next
                while fast is not slow:
                    length += 1
                    fast = fast.next
                return length
        return 0
