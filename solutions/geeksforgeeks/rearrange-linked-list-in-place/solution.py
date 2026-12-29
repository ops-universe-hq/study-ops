class Solution:
    def inPlace(self, root):
        if not root: return root
        slow = fast = root
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        cur,slow.next = slow.next,None
        rev = None
        while cur:
            cur.next,rev,cur = rev,cur,cur.next
        cur = root
        while rev:
            nxt = cur.next
            cur.next = rev
            rev.next,rev = nxt,rev.next
            cur = nxt
        return root
