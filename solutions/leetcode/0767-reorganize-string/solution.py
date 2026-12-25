import collections

class Solution:
    def reorganizeString(self, s: str) -> str:
        count = collections.Counter(s)
        max_count, max_char = 0, ''
        for char, cnt in count.items():
            if cnt > max_count:
                max_count = cnt
                max_char = char

        if max_count > (len(s) + 1) // 2:
            return ""

        res = ["" for _ in range(len(s))]
        idx = 0

        # Place the most frequent character first
        while count[max_char] > 0:
            res[idx] = max_char
            idx += 2
            count[max_char] -= 1

        # Place the rest of the characters
        for char, cnt in count.items():
            while cnt > 0:
                if idx >= len(s):
                    idx = 1
                res[idx] = char
                idx += 2
                cnt -= 1

        return "".join(res)
