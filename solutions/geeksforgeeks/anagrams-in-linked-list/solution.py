class Solution:
    def findAnagrams(self, head, str):
        from collections import Counter,deque
        need = Counter(str)
        window = deque()
        ans = []
        missing = len(str)
        while head:
            ch = head.data
            window.append(head)
            head = head.next
            missing -= need[ch]>0
            need[ch] -= 1
            if len(window)>len(str):
                old = window.popleft().data
                need[old] += 1
                missing += need[old]>0
            if not missing:
                ans.append(window[0])
                window[-1].next = None
                window.clear()
                need = Counter(str)
                missing = len(str)
        return ans
