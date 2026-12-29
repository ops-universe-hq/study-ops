class Solution:
    def modifiedList(self, nums, head):
        banned = set(nums)
        dummy = ListNode(0,head)
        prev = dummy
        while prev.next:
            if prev.next.val in banned:
                prev.next = prev.next.next
            else:
                prev = prev.next
        return dummy.next
